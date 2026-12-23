import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>On a clock with $13$ hours, which number times itself gives $10$? You try them:
$6 \cdot 6 = 36$, that is twice round and $10$ more. So $6$ is a square root of $10$,
and $7$ is another one. For $5$ you search in vain. On a clock with as many hours as
there are atoms in the universe, trying is no longer possible.</p>
<p>This post describes how to take square roots modulo an odd prime $p$: given $a$, find $x$ with
$x^2 \equiv a \pmod p$, or show that there is none. Half of the nonzero residues have two roots and the
other half have none, and <a href="../fermat-euler/index.html">Fermat's Little Theorem and Euler's Theorem</a> tells them apart
with one exponentiation. When $p \equiv 3 \pmod 4$, the root is a single power of $a$. For the other primes,
Alberto Tonelli's method of 1891, rediscovered by Daniel Shanks in 1973, and Michele Cipolla's of 1903 take
$O(\log p)$ multiplications for most primes and $O(\log^2 p)$ at worst.</p>
<p>Square roots modulo a prime recover an elliptic-curve point from its
$x$-coordinate, which halves the size of a public key; they decrypt the Rabin cryptosystem; and the quadratic
sieve needs one for every prime in its factor base.</p>
<p>I like Tonelli-Shanks because it starts from a wrong
answer whose error it can measure, and then removes the error one bit at a time.</p>

<h3 id="which-numbers-are-squares">Which Numbers Are Squares</h3>
<p>The squares of $1, \dots, p - 1$ come in pairs, $x^2 = (p - x)^2$, and no residue is the square of more than two
numbers, since $x^2 - a$ has at most two roots modulo a prime. So exactly $(p - 1)/2$ nonzero residues are
squares, the <em>quadratic residues</em>. <em>Euler's criterion</em> tells them apart:
$a^{(p-1)/2} \equiv 1$ for a square and $-1$ for a non-square. For a square $a = x^2$ that is $x^{p-1} \equiv 1$,
Fermat's theorem. The $(p - 1)/2$ squares are also all the roots of $y^{(p-1)/2} - 1$, which has no other roots,
so the non-squares give $-1$, the only other square root of $1$.</p>
<p>The value is the <em>Legendre symbol</em>
$(a \mid p)$. <a href="../fermat-euler/index.html#squares-and-reciprocity">Fermat's Little Theorem and Euler's Theorem</a> shows quadratic
reciprocity, which relates $(p \mid q)$ to $(q \mid p)$. Applied repeatedly, as in Euclid's algorithm, it gives
the <em>Jacobi symbol</em>, which computes $(a \mid p)$ without any exponentiation. It is defined for odd
composite moduli too, though there a value of $1$ no longer proves that $a$ is a square. Modulo $13$ the squares are $1, 3, 4, 9, 10, 12$:</p>
<img src="img/squares.svg" alt="the residues 1 to 12 modulo 13 in a row, each joined to its square below; x and 13 - x reach the same square, so the squares 1, 3, 4, 9, 10 and 12 are hit twice and the other six never; a to the 6th is +1 under the squares and -1 under the others" style="display: block; width: 90%; margin: 2em auto;"/>

<h3 id="the-easy-primes">The Easy Primes</h3>
<p>If $p \equiv 3 \pmod 4$, then $(p + 1)/4$ is a whole number, and $x = a^{(p+1)/4}$ is a root of any square
$a$: $x^2 = a^{(p+1)/2} = a \cdot a^{(p-1)/2} \equiv a$ by Euler's criterion. Modulo $7$, the root of $2$ is
$2^2 = 4$, and indeed $4^2 = 16 \equiv 2$. That covers half of all primes,
including the Mersenne primes $2^{127} - 1$ and $2^{61} - 1$. For $p \equiv 5 \pmod 8$ there is a similar
formula with one correction, which Ed25519 uses for $2^{255} - 19$. The remaining primes, $p \equiv 1 \pmod 8$,
are the ones that need an algorithm, and they include the primes used for the number-theoretic transform, such
as $998244353 = 119 \cdot 2^{23} + 1$.</p>

<h3 id="tonelli-shanks">Tonelli-Shanks</h3>
<p>Write $p - 1 = q \cdot 2^s$ with $q$ odd. The first guess $x = a^{(q+1)/2}$ has $x^2 = a^{q+1} = a \cdot a^q$,
so with $t = a^q$
$$x^2 \equiv a \cdot t. \tag{1}$$
The error $t$ is $1$ when the guess is right, and in any case its order divides $2^{s-1}$, because
$t^{2^{s-1}} = a^{q 2^{s-1}} = a^{(p-1)/2} = 1$ by Euler's criterion.</p>
<p>Now find a non-square $z$ by trying
$2, 3, 4, \dots$. Half of all residues are non-squares, so this almost always ends after a few tries. Its power
$c = z^q$ has order exactly $2^s$, the largest possible: $c^{2^s} = z^{p-1} = 1$, while
$c^{2^{s-1}} = z^{(p-1)/2} = -1$ by Euler's criterion.</p>
<p>If $t$ has order $2^i$ and $c$ has order $2^m$, starting
with $m = s$, multiply $x$ by $b = c^{2^{m - i - 1}}$ and replace $c$ by $b^2$. Squaring the new $x$ gives
$(x b)^2 = a \cdot t b^2$, so (1) still holds with $t$ multiplied by $b^2$. That $b^2$ has order $2^i$ too, and two
elements of order $2^i$ in a cyclic group multiply to an element of smaller order. So the order of $t$ goes down
at every step, and after at most $s$ steps $t = 1$ and $x^2 = a$:</p>
<img src="img/steps.svg" alt="Tonelli-Shanks for a = 5 modulo 41, where 40 = 5 times 2 cubed: the guess x = 2 has x squared = 5 times 9 with the error 9 of order 4; multiplying x by 38 gives x = 35 with error 40 of order 2; multiplying by 9 gives x = 28 with error 1, and 28 squared = 784 = 5 mod 41" style="display: block; width: 85%; margin: 2em auto;"/>
<p>Each step costs up to $s$ squarings to find the order of $t$, so the method costs $O(\log p + s^2)$
multiplications. For most primes $s$ is small. For $998244353$, with $s = 23$, the squares of $1$ to $20{,}000$ took
$11$ rounds on average and $22$ at most. Daniel Bernstein's table-based variant of 2001 brings the $s^2$ term down when $s$ is large.</p>

<h3 id="cipolla">Cipolla</h3>
<p>Cipolla's method has no $s^2$ term. Find an $r$ for which $r^2 - a$ is a non-square, again by trying, and
calculate with pairs $u + v\omega$, where $\omega$ is a new symbol with $\omega^2 = r^2 - a$. These pairs form a
field of $p^2$ elements, and in it every residue has a square root. Raising to the power $p$ fixes the ordinary
residues and sends $\omega$ to $-\omega$, because $\omega^{p-1} = (r^2 - a)^{(p-1)/2} = -1$. So
$(r + \omega)^{p+1} = (r + \omega)(r - \omega) = r^2 - \omega^2 = a$, and $x = (r + \omega)^{(p+1)/2}$ is a square
root of $a$. Its $\omega$ part always comes out $0$, so it is an ordinary residue. That is one exponentiation
with pairs, about $\log_2 p$ squarings, each costing a few ordinary multiplications. Modulo $13$, $a = 10$ and
$r = 2$ give $\omega^2 = 7$, and $(2 + \omega)^7 = 6$, with $6^2 = 36 \equiv 10$.</p>
<p>The demo's code checked all three methods and Euler's criterion against squaring every residue modulo every
odd prime below $1{,}500$, $165{,}038$ residues in all. It checked the Jacobi symbol against products of
Legendre symbols for odd moduli below $600$. Roots of random squares modulo $2^{127} - 1$, $2^{255} - 19$,
$998244353$, $10^9 + 7$ and $2^{61} - 1$ all squared back to the input.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>legendre(a, p) = <a href="../binary-exponentiation/index.html">pow</a>(a, (p - 1) / 2, p)       # 1, p - 1 (that is -1), or 0

sqrt_mod(a, p) {                     # p an odd prime; a root x with x * x = a (mod p), or none
  if a = 0: return 0
  if legendre(a, p) != 1: return none
  if p mod 4 = 3: return pow(a, (p + 1) / 4, p)
  q <- p - 1; s <- 0
  while q is even: q <- q / 2; s <- s + 1
  z <- 2
  while legendre(z, p) != p - 1: z <- z + 1     # a non-square
  m <- s; c <- pow(z, q, p); t <- pow(a, q, p); x <- pow(a, (q + 1) / 2, p)
  while t != 1 {                     # invariant: x * x = a * t, and t has order 2^i < 2^m
    i <- 0; u <- t
    while u != 1: u <- u * u mod p; i <- i + 1
    b <- c
    repeat m - i - 1 times: b <- b * b mod p
    x <- x * b mod p; c <- b * b mod p; t <- t * c mod p; m <- i
  }
  return x                           # the other root is p - x
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can take a square root modulo a prime and watch the Tonelli-Shanks steps, with the order of the
error falling each time, and compare Cipolla's answer.</p>
'''
demo_js = ESC + r'''

function sqIsPrime(n) {                           // Miller-Rabin with the first 13 prime bases, exact below 3.3 * 10^24
    if (n < 2n) return false;
    for (const q of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n]) { if (n === q) return true; if (n % q === 0n) return false; }
    let d = n - 1n, r = 0; while ((d & 1n) === 0n) { d >>= 1n; r++; }
    for (const b of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n]) {
        let x = powMod(b, d, n); if (x === 1n || x === n - 1n) continue;
        let comp = true; for (let k = 1; k < r; k++) { x = x * x % n; if (x === n - 1n) { comp = false; break; } }
        if (comp) return false;
    }
    return true;
}
function sqRun() {
    const out = document.getElementById('sqout');
    let a, p;
    try { a = BigInt(document.getElementById('sqa').value.trim()); p = BigInt(document.getElementById('sqp').value.trim()); }
    catch (e) { out.textContent = 'Whole numbers only.'; return; }
    if (p < 3n || p % 2n === 0n || !sqIsPrime(p)) { out.textContent = p + ' is not an odd prime.'; return; }
    a = ((a % p) + p) % p;
    const L = legendre(a, p), J = jacobi(a, p);
    let html = '<p>(' + a + ' | ' + p + ') = ' + L + ' by Euler\'s criterion, ' + J + ' by the Jacobi symbol. ';
    if (L !== 1) { out.innerHTML = html + (a === 0n ? 'The only root of 0 is 0.' : escapeHtml(String(a)) + ' is not a square modulo ' + p + ': it has no root.') + '</p>'; return; }
    const roots = sqrtMod(a, p);
    html += 'Roots: ' + roots.join(' and ') + '.</p>';
    if ((p & 3n) === 3n) html += '<p>p ≡ 3 (mod 4): x = a<sup>(p+1)/4</sup> directly.</p>';
    const st = []; const x = sqrtTonelli(a, p, st), info = {}; const y = sqrtCipolla(a, p, info);
    const ord = t => { let i = 0; while (t !== 1n) { t = t * t % p; i++; } return i; };
    html += '<p>Tonelli-Shanks: p − 1 = ' + st[0].q + ' · 2<sup>' + st[0].s + '</sup>, non-square z = ' + st[0].z + '.</p><table class="sqtab"><tr><th>step</th><th>x</th><th>error t = x² / a</th><th>order of t</th></tr>';
    st.forEach((r, k) => html += '<tr><td>' + k + '</td><td>' + r.x + '</td><td>' + r.t + '</td><td>2<sup>' + ord(r.t) + '</sup></td></tr>');
    html += '</table><p>Cipolla: r = ' + info.r + ', ω² = r² − a = ' + info.w2 + ', (r + ω)<sup>(p+1)/2</sup> = ' + y + ' + ' + info.v + 'ω. Check: ' + x + '² mod p = ' + (x * x % p) + '.</p>';
    out.innerHTML = html;
}
function sqSet(a, p) { document.getElementById('sqa').value = a; document.getElementById('sqp').value = p; sqRun(); }
'''
demo_html = r'''
<style>.sqtab { border-collapse: collapse; font-size: 0.8em; margin: 0.5em 0; } .sqtab td, .sqtab th { padding: 0.1em 0.7em; text-align: right; }</style>
<div id="demo">
  <p><label>a <input id="sqa" value="5" size="24" onchange="sqRun()" /></label>
  <label>p <input id="sqp" value="41" size="24" onchange="sqRun()" /></label>
  <button onClick="sqRun()">Square root</button>
  <button onClick="sqSet('7', '998244353')">mod 998244353</button>
  <button onClick="sqSet('2', '1000000007')">mod 10^9 + 7</button>
  <button onClick="sqSet('5', '13')">a non-square</button></p>
  <div id="sqout"></div>
</div>'''
further = [
 '<li>Five Number-Theoretic Algorithms - Shanks (1973), Proceedings of the Second Manitoba Conference on Numerical Mathematics, where the method was rediscovered.</li>',
 '<li>Un metodo per la risoluzione della congruenza di secondo grado - Cipolla (1903), Rendiconto dell\'Accademia delle Scienze Fisiche e Matematiche di Napoli.</li>',
 '<li><a rel="external" href="https://cr.yp.to/papers.html#sqroot">Faster Square Roots in Annoying Finite Fields</a> - Bernstein (2001), Tonelli-Shanks with tables for large powers of two.</li>',
 '<li>A Course in Computational Algebraic Number Theory - Cohen (1993), section 1.5, square roots modulo p and the Jacobi symbol.</li>',
]
page('square-roots-mod-p/index.html', 'Square Roots Modulo a Prime', body, 'cores/square-roots-mod-p.js', demo_js, demo_html, 'sqRun();', further)
