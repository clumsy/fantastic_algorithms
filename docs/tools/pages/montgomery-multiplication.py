import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Dividing by $10$ is easy when the number ends in $0$: you strike out the
zero. $36$ doesn't. But suppose only the remainder modulo $7$ matters to you.
Then you may add $7$ as often as you like, and $36 + 7 + 7 = 50$. Strike out
the zero and you have $5$, which is $36$ divided by $10$, modulo $7$. No real
division was needed.</p>
<p>This post describes Montgomery multiplication, which computes $a b \bmod n$ without dividing by $n$.
Public-key cryptography is mostly modular multiplication. A 2048-bit
<a href="../rsa/index.html">RSA</a> signature or <a href="../diffie-hellman/index.html">Diffie-Hellman Key Exchange</a> is about $3{,}000$ of them, and each
<a href="../miller-rabin/index.html">Miller-Rabin Primality Test</a> round is a full exponentiation. The multiplication
itself is cheap. Reducing the double-length product modulo $n$ is the slow part, because it needs a
division, the slowest arithmetic instruction a processor has and the hardest to make run in constant time.</p>
<p>Peter Montgomery's 1985 trick replaces the division by $n$ with a division by a power of two, which is a
shift. It is how OpenSSL, GMP and hardware crypto engines do modular arithmetic, and how
elliptic-curve code multiplies in a prime field.</p>
<p>I like it because it changes the question: instead of
computing $ab \bmod n$, it computes something slightly different that is easy, and arranges for the
difference to cancel.</p>

<h3 id="montgomery-form">Montgomery Form</h3>
<p>Pick $R = 2^k &gt; n$, with $n$ odd so that $R$ has an inverse modulo $n$. Represent each number $a$ by
$\tilde a = aR \bmod n$, its Montgomery form. The product of two such numbers is
$\tilde a \tilde b = abR^2$, one factor of $R$ too many. So the basic operation, REDC, takes $t &lt; nR$ and
returns $tR^{-1} \bmod n$:
$$\text{REDC}(\tilde a \tilde b) = abR^2 \cdot R^{-1} = abR \bmod n = \widetilde{ab}.$$
Products stay in Montgomery form, as do sums and differences. Converting in costs one REDC of
$a \cdot (R^2 \bmod n)$, and converting out costs one REDC of $\tilde a$. For an exponentiation, which multiplies
thousands of times between one conversion in and one out, those two conversions are negligible.</p>

<h3 id="redc">Dividing by R Instead</h3>
<p>Dividing $t$ by $R$ is a shift, but only if the low $k$ bits of $t$ are zero. Adding a multiple of $n$
does not change $t$ modulo $n$, so add the multiple that clears them. With
$$n' = -n^{-1} \bmod R, \quad \text{that is} \quad n n' \equiv -1 \pmod R, \tag{1}$$
computed once, take
$$m = (t \bmod R) \cdot n' \bmod R. \tag{2}$$
By (2), $m n \equiv t\, n' n \pmod R$, and by (1) that is $-t$. So $t + mn \equiv t - t \equiv 0 \pmod R$: the
low $k$ bits of $t + mn$ are zero, and dividing by $R$ is exact. The result
$$u = \frac{t + mn}{R} \equiv tR^{-1} \pmod n,$$
because $uR = t + mn \equiv t \pmod n$, and multiplying by $R^{-1}$ gives the congruence.
Both "mod $R$" steps are masks of the low $k$ bits. Since $t &lt; nR$ and $m &lt; R$, $u &lt; 2n$, so one
conditional subtraction finishes the job. For $n = 97$ and $R = 128$:</p>
<img src="img/redc.svg" alt="a worked Montgomery product for n = 97, R = 128 and n prime = 95: 45 and 78 have Montgomery forms 37 and 90; their product t = 3330; m = 62; m n = 6014; t + m n = 9344, whose low 7 bits are zero; shifted right by 7 it is 73, which is 45 times 78 times 128 mod 97, and 73 times the inverse of R is 18 = 45 times 78 mod 97" style="display: block; width: 95%; margin: 2em auto;"/>
<p>$n'$ needs no division either. If $x n \equiv 1 \pmod{2^j}$, write $n x = 1 + \delta 2^j$. Then
$n \cdot x(2 - nx) = (1 + \delta 2^j)(1 - \delta 2^j) = 1 - \delta^2 2^{2j}$, so $x(2 - nx)$ is an inverse modulo
$2^{2j}$. This is <a href="../newtons-method/index.html">Newton's Method</a> for $1/n$ run on the 2-adic integers, and
the number of correct bits doubles each step. Any odd $n$ is its own inverse modulo $8$, so $3$ correct
bits double to $6$, $12$, $24$, and $2{,}048$ bits take $10$ steps.</p>

<h3 id="word-by-word">Word by Word</h3>
<p>Real implementations do not form the whole $2k$-bit product first. They process the multiplier one
machine word at a time. Add $a \cdot b_i$ to the running sum, then add the multiple of $n$ that zeroes its
lowest word, then drop that word. The running sum never grows beyond $n$ plus two words, so the whole
product needs $s$ extra words of memory for an $s$-word modulus and $2s^2 + s$ word multiplications. Koç,
Acar and Kaliski compared five arrangements of these loops, and the CIOS order used in the demo's code is the
usual choice. The demo's version uses 16-bit words, so every product fits exactly in a JavaScript number. It
matched the BigInt REDC on $400$ random moduli up to $640$ bits.</p>
<p>The other division-free method is Barrett's (1986). Precompute $\mu = \lfloor 4^k / n\rfloor$ once, and
estimate the quotient of $t$ by $n$ with two multiplications and shifts. The estimate is never more than two
too small, so at most two subtractions correct it. That held on all $2{,}000$ tests. Barrett needs no change
of representation, which suits a single reduction. Montgomery is a little cheaper per product, which suits
long chains.</p>

<h3 id="in-practice">In Practice</h3>
<ul>
<li><em>Speed</em>: in C with machine words, REDC avoids a division instruction that costs tens of
cycles per word. In JavaScript BigInt, whose division is native code, the gain is smaller. A 2048-bit
exponentiation took $5.5$ ms with REDC and $10.5$ ms with <code>%</code> in the tests, but over repeated
runs on $1{,}024$ to $4{,}096$ bits REDC was anywhere from $0.6$ to $1.7$ times as fast.</li>
<li><em>Constant time</em>: the final conditional subtraction leaks timing. Constant-time code
subtracts always and selects the result with a mask, or keeps values below $2n$ and skips it.</li>
<li><em>Odd moduli only</em>: RSA moduli and the primes of Diffie-Hellman and elliptic curves are all
odd. Even moduli are split into a power of two and an odd part, combined with <a href="../chinese-remainder/index.html">Chinese Remainder Theorem</a>.</li>
</ul>
<p>The demo's code was checked on $4{,}800$ products with random moduli of $3$ to $2{,}048$ bits, on $300$
exponentiations, and on every product modulo each odd number below $200$. Miller-Rabin rebuilt
on it matched trial division below $20{,}000$, rejected the Carmichael numbers and confirmed the Mersenne
primes $2^{127} - 1$ and $2^{521} - 1$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>setup(n) {                            # n odd, R = 2^k > n
  n' <- -n^-1 mod R                   # Newton: x <- x (2 - n x) mod R
  R2 <- R^2 mod n                     # the one real division
}
redc(t) {                             # t < n R
  m <- ((t mod R) * n') mod R         # masks, no division
  u <- (t + m * n) / R                  # exact: a shift by k
  return u >= n ? u - n : u
}
mul(aR, bR) = redc(aR * bR)           # = abR mod n
to(a) = redc(a * R2);  from(aR) = redc(aR)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter an odd modulus and two numbers and follow one Montgomery product step by step, or
time an exponentiation with REDC against BigInt <code>%</code>.</p>
'''
demo_js = ESC + r'''

function mmParse(id) { const s = document.getElementById(id).value.trim().replace(/[_,\s]/g, ''); if (!/^(0x[0-9a-f]+|[0-9]+)$/i.test(s)) return null; return BigInt(s); }
function mmRun() {
    const n = mmParse('mmn'), a = mmParse('mma'), b = mmParse('mmb'), out = document.getElementById('mmout');
    if (n === null || a === null || b === null) { out.textContent = 'Enter whole numbers, decimal or 0x hex.'; return; }
    if (n <= 1n || (n & 1n) === 0n) { out.textContent = 'The modulus must be odd and greater than 1.'; return; }
    if (bitLength(n) > 4096) { out.textContent = 'Up to 4,096 bits here.'; return; }
    const M = montgomery(n), A = M.to(a), B = M.to(b), t = A * B, mask = M.R - 1n, m = ((t & mask) * M.nPrime) & mask, s = t + m * n, u = s >> BigInt(M.k), r = u >= n ? u - n : u, ab = M.from(r);
    const show = x => { const d = x.toString(); return d.length > 60 ? d.slice(0, 28) + '…' + d.slice(-28) + ' (' + d.length + ' digits)' : d; };
    const low = x => { const z = (x & mask).toString(2).padStart(Math.min(M.k, 32), '0'); return M.k > 32 ? '…' + z.slice(-32) : z; };
    out.innerHTML = '<pre style="font-size: 0.8em; white-space: pre-wrap; overflow-wrap: anywhere;">' + escapeHtml([
        'n  = ' + show(n) + '   (' + M.k + ' bits, R = 2^' + M.k + ')',
        "n' = -n^-1 mod R = " + show(M.nPrime),
        'aR mod n = ' + show(A) + ',  bR mod n = ' + show(B),
        't = (aR)(bR)       = ' + show(t),
        'm = (t mod R) n\' mod R = ' + show(m),
        't + m n            = ' + show(s) + '   low ' + Math.min(M.k, 32) + ' bits: ' + low(s),
        '(t + m n) >> ' + M.k + '   = ' + show(u) + (u >= n ? '   >= n, subtract n' : '   < n'),
        'result abR mod n  = ' + show(r),
        'from Montgomery form: ' + show(ab) + (ab === a * b % n ? '  = a b mod n, checked' : '  MISMATCH'),
    ].join('\n')) + '</pre>';
}
function mmTime() {
    const n = mmParse('mmn'), out = document.getElementById('mmtime');
    if (n === null || n <= 1n || (n & 1n) === 0n) { out.textContent = 'Enter an odd modulus first.'; return; }
    const M = montgomery(n), a = (n * 3n) / 7n, e = n - 2n;
    let t0 = performance.now(); const x = M.pow(a, e); const tm = performance.now() - t0;
    t0 = performance.now(); const y = powModPlain(a, e, n); const tp = performance.now() - t0;
    out.textContent = 'a^(n-2) mod n for a ' + M.k + '-bit n: REDC ' + tm.toFixed(2) + ' ms, BigInt % ' + tp.toFixed(2) + ' ms' + (x === y ? ', same result.' : ', DIFFERENT results.');
}
function mmBig() { let x = 1n; for (let i = 0; i < 2048; i += 30) x = (x << 30n) | BigInt(Math.floor(Math.random() * 2 ** 30)); x = (x & ((1n << 2048n) - 1n)) | (1n << 2047n) | 1n; document.getElementById('mmn').value = x.toString(); document.getElementById('mma').value = (x / 3n).toString(); document.getElementById('mmb').value = (x / 5n).toString(); mmRun(); }
'''
demo_html = r'''
<div id="demo">
  n <input id="mmn" value="97" size="24"/> a <input id="mma" value="45" size="12"/> b <input id="mmb" value="78" size="12"/>
  <button onClick="mmRun()">Multiply</button>
  <button onClick="mmBig()">Random 2048-bit n</button>
  <button onClick="mmTime()">Time a^(n-2) mod n</button>
  <div id="mmout"></div>
  <p id="mmtime"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1090/S0025-5718-1985-0777282-X">Modular Multiplication Without Trial Division</a> - Montgomery (1985), Mathematics of Computation.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/3-540-47721-7_24">Implementing the Rivest Shamir and Adleman Public Key Encryption Algorithm on a Standard Digital Signal Processor</a> - Barrett (1986), Crypto 86, Barrett reduction.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/40.502403">Analyzing and Comparing Montgomery Multiplication Algorithms</a> - Koç, Acar and Kaliski (1996), IEEE Micro, the word-by-word orders.</li>',
]
page('montgomery-multiplication/index.html', 'Montgomery Multiplication', body, 'cores/montgomery-multiplication.js', demo_js, demo_html, 'mmRun(); mmTime();', further)
