import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Dividing by $10$ is easy when the number ends in $0$: you strike out the zero. $36$ doesn't. But suppose only the remainder modulo $7$
matters to you. Then you may add $7$ as often as you like, and $36 + 7 + 7 = 50$. Strike out the zero and you have $5$, which is $36$ divided by $10$,
modulo $7$. No real division was needed.</p>
<p>Computers love this. Dividing by a number like $7$ is the slowest thing a processor does with whole numbers, and striking out zeros costs next to
nothing. Every time your browser opens a secure page, it computes thousands of products and wants to know what each leaves when divided by some huge number.
It does it like this.</p>
<p>Peter Montgomery published the trick in 1985.</p>
<p>I like it because it answers a slightly different question that is easier, and arranges things so that the difference cancels out.</p>

<h3 id="one-product">One Product</h3>
<p>What does $45 \cdot 78$ leave when divided by $97$? The usual way is $45 \cdot 78 = 3510$, and then you have to divide by $97$.</p>
<p><b>First give both numbers two zeros</b> and take what is left. $4500$ leaves $38$, and $7800$ leaves $40$. From now on you work with these. Then
multiply them, add the right number of $97$s, and strike out two zeros:</p>
<table class="steps">
<tbody>
<tr><td>38 · 40</td><td>1520</td></tr>
<tr><td>add 40 · 97</td><td>3880</td></tr>
<tr><td>together</td><td>5400</td></tr>
<tr><td>strike out 00</td><td class="result">54</td></tr>
</tbody>
</table>
<p>$54$ is the result, and it still has its two zeros inside. To get rid of them, do the last two steps once more. $54 + 18 \cdot 97 = 1800$, and
without the zeros that is $18$. Check it: $3510 = 36 \cdot 97 + 18$.</p>
<p><b>Why give them zeros at all?</b> Each product loses two zeros when you strike them out. If both numbers bring two with them, there are four, and
two are left over. So the result is a number of the same kind, and you can go on with it.</p>
<p><b>That is where it pays.</b> For one product it is a detour. But for a power you multiply thousands of times, and you put the zeros in only once at the start
and take them out once at the end.</p>

<h3 id="redc">How Many Do You Add?</h3>
<p>$1520$ ends in $20$. You need a multiple of $97$ that ends in $80$, so that together they end in $00$.</p>
<p><b>Do it digit by digit.</b> The last digit is a $0$ already, so strike it out, and $152$ is left. Now it ends in $2$. A multiple of $97$ that ends in
$8$ is $4 \cdot 97 = 388$. Together that is $540$, and without the zero $54$. You only need to know which multiple of $7$ ends in which digit, and
there are just ten of those.</p>
<p><b>Or do it at once.</b> $67 \cdot 97 = 6499$ ends in $99$, which is one less than $100$. So take the last two digits, $20$, times $67$. That is $1340$, and
its last two digits are $40$. That is how many you add. The $67$ belongs to the $97$, and you compute it once.</p>
<p><b>In general</b> let $n$ be the number that you divide by, and $R$ a power of ten or two that is larger. Find $n'$ so that $n n'$ is one less than a multiple of
$R$. For a number $t$ take
$$m = (t \bmod R) \cdot n' \bmod R, \qquad u = \frac{t + m n}{R}.$$
The division comes out even. $u$ is less than $2n$, so perhaps you have to take away $n$ once. This step is called REDC.</p>

<h3 id="montgomery-form">With Zeros and Ones</h3>
<p>A computer strikes out zeros in binary. So $R$ is $128$ and not $100$, and the last seven bits have to become zero. Here is the same product once more:</p>
<img src="img/redc.svg" alt="a worked Montgomery product for n = 97, R = 128 and n prime = 95: 45 and 78 have Montgomery forms 37 and 90; their product t = 3330; m = 62; m n = 6014; t + m n = 9344, whose low 7 bits are zero; shifted right by 7 it is 73, which is 45 times 78 times 128 mod 97, and 73 times the inverse of R is 18 = 45 times 78 mod 97" style="display: block; width: 90%; margin: 2em auto;"/>
<p><b>The number must be odd.</b> The multiples of an even number are all even, so you could never turn a last bit $1$ into a $0$. In
<a href="../rsa/index.html">RSA</a> and <a href="../diffie-hellman/index.html">Diffie-Hellman</a> it always is odd.</p>
<p><b>How do you find $n'$?</b> You double the number of correct bits again and again. This is <a href="../newtons-method/index.html">Newton's
Method</a>, on the bits from the right. For a number with $2{,}048$ bits it takes ten steps.</p>

<h3 id="word-by-word">Word by Word</h3>
<p>Real numbers in cryptography have $2{,}048$ bits or more. A processor works on $64$ of them at a time, one word. So you do it like the digits
above. Multiply by one word, add the right multiple of $n$, and strike out one word of zeros. Then take the next one.</p>
<p>The number in the middle never gets longer than $n$ and two words more. So you need hardly any extra memory.</p>

<h3 id="in-practice">Is It Worth It?</h3>
<p><b>In a language like C it is.</b> A division costs tens of clock cycles for every word, and here there is none. OpenSSL and the chips in bank cards
work like this.</p>
<p><b>In JavaScript it depends.</b> There the division of large numbers is built in and fast. In the tests a power with $2{,}048$ bits took $5.5$ ms like
this and $10.5$ ms with division. In other runs it was anything from a little slower to $1.7$ times as fast. Try it in the demo.</p>
<p><b>For a single remainder it isn't.</b> Then putting the zeros in costs more than you save. Barrett's method is better there. It guesses how often $n$ fits, with
two multiplications, and is never more than two off.</p>
<p><b>Watch the last step.</b> Sometimes you take away $n$ and sometimes you don't. Somebody with a clock can see the difference, and learn something about a
secret key. So real programs always take it away and then choose between the two results.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># n is odd, and R = 2^k is larger than n
prepare(n) {
  # n * n1 is one less than a multiple of R
  n1 <- -(inverse of n) mod R
  R2 <- R^2 mod n        # the only real division
}

# strike out k zeros
redc(t) {
  m <- (last k bits of t) * n1, last k bits of that
  u <- (t + m * n) / R   # comes out even: a shift
  if u >= n: u <- u - n
  return u
}

put_in(a)   = redc(a * R2)
multiply(a, b) = redc(a * b)
take_out(a) = redc(a)
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the product from above, with zeros and ones. Take other numbers, or a huge one. The last button compares the time for a
large power with and without division.</p>
'''
demo_js = ESC + r'''

function mmParse(id) { const s = document.getElementById(id).value.trim().replace(/[_,\s]/g, ''); if (!/^(0x[0-9a-f]+|[0-9]+)$/i.test(s)) return null; return BigInt(s); }
function mmRun() {
    const n = mmParse('mmn'), a = mmParse('mma'), b = mmParse('mmb'), out = document.getElementById('mmout');
    if (n === null || a === null || b === null) { out.textContent = 'Enter whole numbers, decimal or 0x hex.'; return; }
    if (n <= 1n || (n & 1n) === 0n) { out.textContent = 'n must be odd and greater than 1.'; return; }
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
    out.textContent = 'The power a^(n-2) for an n with ' + M.k + ' bits took ' + tm.toFixed(2) + ' ms like this and ' + tp.toFixed(2) + ' ms with division' + (x === y ? '. The results are the same.' : ', and the results are DIFFERENT.');
}
function mmBig() { let x = 1n; for (let i = 0; i < 2048; i += 30) x = (x << 30n) | BigInt(Math.floor(Math.random() * 2 ** 30)); x = (x & ((1n << 2048n) - 1n)) | (1n << 2047n) | 1n; document.getElementById('mmn').value = x.toString(); document.getElementById('mma').value = (x / 3n).toString(); document.getElementById('mmb').value = (x / 5n).toString(); mmRun(); }
'''
demo_html = r'''
<div id="demo">
  n <input id="mmn" value="97" size="24"/> a <input id="mma" value="45" size="12"/> b <input id="mmb" value="78" size="12"/>
  <button onClick="mmRun()">Multiply</button>
  <button onClick="mmBig()">A huge n</button>
  <button onClick="mmTime()">Which is faster?</button>
  <div id="mmout"></div>
  <p id="mmtime"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1090/S0025-5718-1985-0777282-X">Modular Multiplication Without Trial Division</a> - Montgomery (1985), Mathematics of Computation.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/3-540-47721-7_24">Implementing the Rivest Shamir and Adleman Public Key Encryption Algorithm on a Standard Digital Signal Processor</a> - Barrett (1986), Crypto 86, Barrett reduction.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/40.502403">Analyzing and Comparing Montgomery Multiplication Algorithms</a> - Koç, Acar and Kaliski (1996), IEEE Micro, the word-by-word orders.</li>',
]
page('montgomery-multiplication/index.html', 'Montgomery Multiplication', body, 'cores/montgomery-multiplication.js', demo_js, demo_html, 'mmRun(); mmTime();', further)
