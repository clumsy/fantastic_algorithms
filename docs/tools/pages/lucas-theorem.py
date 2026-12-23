import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Take Pascal's triangle and colour every odd number. A pattern appears:
triangles made of triangles made of triangles, for ever. Why should adding
neighbouring numbers draw a fractal?</p>
<p>The reason also tells you how to compute a binomial coefficient
$\binom{n}{k}$ modulo $m$ when $n$ is far too large for a table of
factorials, say $n = 10^{18}$. For a prime modulus $p$,
<em>Lucas' theorem</em> (Édouard Lucas, 1878) reduces it to binomials
of base-$p$ digits. <em>Kummer's theorem</em> (1852) says how many times
$p$ divides $\binom{n}{k}$. Together with a factorial formula for prime
powers and <a href="../chinese-remainder/index.html">Chinese Remainder Theorem</a>, they give $\binom{n}{k} \bmod m$ for any $m$.
Contest problems ask for this constantly, often with a small or composite
modulus where the usual "factorials and inverses mod a large prime"
breaks down. I like Lucas' theorem because one line of algebra explains
the fractal in Pascal's triangle.</p>

<h3 id="lucas-theorem">Lucas' Theorem</h3>
<p>Write $n$ and $k$ in base $p$: $n = n_r \dots n_1 n_0$ and
$k = k_r \dots k_1 k_0$. Then
$$\binom{n}{k} \equiv \prod_i \binom{n_i}{k_i} \pmod p,$$
with $\binom{a}{b} = 0$ when $b &gt; a$. For example, $10 = 101_3$ and
$4 = 011_3$, and the middle digit of $4$ exceeds that of $10$, so $3$
divides $\binom{10}{4} = 210$. The proof is one identity: modulo $p$,
$(1 + x)^p \equiv 1 + x^p$, because $p$ divides every
$\binom{p}{j}$ with $0 &lt; j &lt; p$. Applying it $i$ times gives $(1 + x)^{p^i} \equiv 1 + x^{p^i}$. Since
$n = \sum_i n_i p^i$,
$(1 + x)^n = \prod_i \left((1 + x)^{p^i}\right)^{n_i} \equiv \prod_i (1 + x^{p^i})^{n_i}$,
and the coefficient of $x^k$ on the right picks out one term from each
factor, $\binom{n_i}{k_i}$, because base-$p$ digits are unique.</p>
<p>Each digit's binomial needs factorials below $p$, so a table of $p$
factorials and $O(\log_p n)$ steps answer any query. For $p = 2$ it says
$\binom{n}{k}$ is odd exactly when every bit of $k$ is also set in $n$,
which draws Sierpiński's triangle:</p>
<img src="img/pascal.svg" alt="Pascal's triangle modulo 2 for rows 0 to 31, showing Sierpinski's triangle, and modulo 3 for rows 0 to 26, with residues 1 in blue and 2 in red, also self-similar" style="display: block; width: 90%; margin: 2em auto;"/>

<h3 id="kummer-and-prime-powers">Kummer and Prime Powers</h3>
<p>Kummer's theorem: the exponent of $p$ in $\binom{n}{k}$ is the number
of carries when $k$ and $n - k$ are added in base $p$. Lucas'
theorem only sees whether that exponent is zero. For $\binom{10}{4}$, add
$4 = 11_3$ and $6 = 20_3$. There is one carry, and $210 = 3 \cdot 70$ has
exactly one factor $3$.</p>
<p>For a prime power $p^e$, split each factorial into its powers of $p$
and the rest: $n! = p^{v} \cdot n!_p$, where $n!_p$ is the product of the
factors of $n!$ with every $p$ removed. The numbers from $1$ to $n$ not
divisible by $p$ repeat in blocks of $p^e$ modulo $p^e$, and removing
one $p$ from each multiple of $p$ leaves $1, 2, \dots, \lfloor n/p \rfloor$,
so
$$n!_p \equiv \big(\textstyle\prod_{j \le p^e,\ p \nmid j} j\big)^{\lfloor n / p^e \rfloor} \cdot \prod_{j \le n \bmod p^e,\ p \nmid j} j \cdot \lfloor n/p \rfloor!_p \pmod{p^e}.$$
With a table of the partial products this takes $O(\log_p n)$ steps. Then
$\binom{n}{k} \equiv p^{v} \cdot n!_p \,/\, (k!_p\,(n-k)!_p) \pmod{p^e}$,
where $v$ is Kummer's count of carries and the division is by a number
coprime to $p$. For a general $m$, factor it into prime powers, solve
each, and combine with the Chinese remainder theorem.</p>

<h3 id="implementation">Implementation</h3>
<p>The demo's code uses BigInt throughout, so $n$ can have any number of
digits. Lucas, Kummer, the prime-power formula and the general modulus
matched exact binomials, computed by Pascal's rule for $n$ up to $260$,
on $3{,}000$ random cases with moduli up to $5{,}000$. The precomputed
tables have $p$ or $p^e$ entries, so the demo limits each prime power in
the modulus to a million.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>binom_mod_p(n, k, p) {          # Lucas
  r <- 1
  while n > 0 or k > 0 {
    a <- n mod p; b <- k mod p
    if b > a: return 0
    r <- r * fact[a] / (fact[b] fact[a - b])
    n <- n / p; k <- k / p
  }
  return r
}

binom_mod(n, k, m):
  for each p^e in m: solve mod p^e
  combine by the Chinese remainder theorem
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter $n$, $k$ and a modulus $m$. The demo shows the
base-$p$ digits for each prime $p$ dividing $m$, the power of $p$ that
divides $\binom{n}{k}$, and the result. The default modulus is $142{,}857 = 3^3 \cdot 11 \cdot 13 \cdot 37$.</p>
'''
demo_js = ESC + r'''

function luRun() {
    const out = document.getElementById('luout'), ns = document.getElementById('lun').value.trim(), ks = document.getElementById('luk').value.trim(), m = Math.floor(+document.getElementById('lum').value);
    if (!/^\d+$/.test(ns) || !/^\d+$/.test(ks)) { out.textContent = 'n and k must be whole numbers.'; return; }
    if (!(m >= 1) || m > 1e12) { out.textContent = 'The modulus must be between 1 and 10^12.'; return; }
    const n = BigInt(ns), k = BigInt(ks), fs = factorise(m);
    if (fs.some(([p, e]) => p ** e > 1e6)) { out.textContent = 'Each prime power in the modulus must be at most 1,000,000 for the demo (its table has that many entries).'; return; }
    const digits = (x, p) => { const d = []; do { d.push(x % BigInt(p)); x /= BigInt(p); } while (x > 0n); return d; };
    let html = '';
    for (const [p, e] of fs) {
        const dn = digits(n, p), dk = digits(k, p), L = Math.max(dn.length, dk.length), v = k <= n ? carries(n, k, p) : 0;
        const show = L <= 24;
        const res = e === 1 ? binomModPrime(n, k, p) : binomModPrimePower(n, k, p, e);
        html += '<p><strong>mod ' + p + (e > 1 ? '<sup>' + e + '</sup>' : '') + '</strong>: ' + (show ? 'base-' + p + ' digits of n ' + [...Array(L)].map((_, i) => dn[L - 1 - i] ?? 0n).join(' · ') + ', of k ' + [...Array(L)].map((_, i) => dk[L - 1 - i] ?? 0n).join(' · ') + '; ' : '') +
            (k > n ? 'k > n, so 0.' : (v ? p + (v > 1 ? '<sup>' + v + '</sup>' : '') + ' divides C(n, k) (' + v + ' carr' + (v === 1 ? 'y' : 'ies') + ' adding k and n − k)' : p + ' does not divide C(n, k) (no carries adding k and n − k)') + '; C(n, k) ≡ ' + res + '.') + '</p>';
    }
    html += '<p>C(n, k) mod ' + m + ' = <strong>' + binomMod(n, k, m) + '</strong>' + (fs.length > 1 ? ', combined by the Chinese remainder theorem.' : '.') + '</p>';
    out.innerHTML = html;
}
'''
demo_html = r'''
<div id="demo">
  <label>n <input id="lun" size="22" value="1000000000000000000"/></label>
  <label>k <input id="luk" size="12" value="12"/></label>
  <label>m <input id="lum" size="10" value="142857"/></label>
  <button onClick="luRun()">Compute</button>
  <div id="luout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.2307/2369308">Théorie des fonctions numériques simplement périodiques</a> - Lucas (1878), with the theorem.</li>',
 '<li><a rel="external" href="https://doi.org/10.1515/crll.1852.44.93">Über die Ergänzungssätze zu den allgemeinen Reciprocitätsgesetzen</a> - Kummer (1852), with the carries theorem.</li>',
 '<li>Binomial Coefficients Modulo Prime Powers - Granville (1997), Canadian Mathematical Society Conference Proceedings 20.</li>',
]
page('lucas-theorem/index.html', "Lucas' Theorem and Binomials Modulo m", body, 'cores/lucas-theorem.js', demo_js, demo_html, 'luRun();', further)
