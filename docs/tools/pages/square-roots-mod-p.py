import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>On a clock with $13$ hours, which number times itself gives $10$? Try them. $6 \cdot 6 = 36$, and that is twice round and $10$ more. So $6$ is a square root of $10$. And $7$ is another one, because $49$ is three times round and $10$.</p>
<p>Now try $5$. You search in vain. No number on this clock gives $5$.</p>
<p>With $13$ hours you can try them all. On the clocks of secret codes there are more hours than atoms in the universe. There you need an idea.</p>
<p>Your phone does this many times a day. A key for a secure connection is a point on a curve, with two numbers. To save room only one of them is sent, and the other is worked out with a square root on a clock.</p>
<p>Alberto Tonelli found a method in 1891. Nobody noticed, and Daniel Shanks found it again eighty years later.</p>
<p>I like it because you begin with a wrong answer and then repair it, step by step, until it is right.</p>

<h3 id="which-numbers-are-squares">All the Squares</h3>
<p>Square every number on the clock with $13$ hours:</p>
<table class="steps">
<thead><tr><th>x</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th><th>10</th><th>11</th><th>12</th></tr></thead>
<tbody>
<tr><td>x&sup2;</td><td>1</td><td>4</td><td>9</td><td>3</td><td>12</td><td class="result">10</td><td class="result">10</td><td>12</td><td>3</td><td>9</td><td>4</td><td>1</td></tr>
</tbody>
</table>
<p><b>Read it backwards, and it is the same.</b> $6$ and $7$ have the same square, and so have $5$ and $8$. If you go $6$ hours forward or $6$ hours back, you come to $6$ or to $7$, and the minus sign disappears when you square. So if there is one root, there are two.</p>
<p><b>So half of all numbers have no root.</b> Only $1, 3, 4, 9, 10$ and $12$ appear.</p>
<img src="img/squares.svg" alt="the numbers 1 to 12 on a clock with 13 hours, each joined to its square below; the squares 1, 3, 4, 9, 10 and 12 are hit twice and are blue, the others never; below, the sixth power is plus 1 for the squares and minus 1 for the others"/>
<p><b>Is there a root at all?</b> You can find out without searching. Take the number to the power $6$, half of $12$. For squares you get $1$, and for all others $12$, which is $-1$ on this clock. This works on every clock with a prime number of hours, and even a huge power takes only a few hundred steps. See <a href="../fermat-euler/index.html">Fermat's Little Theorem</a>.</p>

<h3 id="the-easy-primes">Half of the Clocks Are Easy</h3>
<p>Take a clock with $23$ hours. Add one and divide by four, and you get $6$. <b>Now the sixth power of a number is its root.</b> Look for the root of $13$. $13^6$ is $6$ on this clock. And $6 \cdot 6 = 36$, which is $13$. Done.</p>
<p>Why? If you square $13^6$, you get $13^{12}$, and that is $13 \cdot 13^{11}$. But $11$ is half of $22$, so $13^{11}$ is $1$ for a square. What is left is $13$.</p>
<p>It works whenever the number of hours leaves the remainder $3$ after dividing by $4$. That is true for half of all primes. So people who design secret codes like to take such a clock.</p>

<h3 id="tonelli-shanks">Repairing a Wrong Answer</h3>
<p>Now a clock with $41$ hours. Look for the root of $5$. $42$ can't be divided by $4$. So make a guess with the odd part of $40$. $40 = 8 \cdot 5$, and the guess is $5^3 = 125$, which is $2$.</p>
<p>Is it right? $2 \cdot 2 = 4$ and not $5$. But you can say exactly how wrong it is. $4 = 5 \cdot 9$ on this clock, because $45$ is once round and $4$. <b>So the error is $9$.</b> If the error were $1$, you would be done.</p>
<p><b>How far is $9$ from $1$?</b> Square it, and you get $81$, which is $40$. Square that, and you get $1$. So it takes two squarings. Now multiply the guess by a suitable number, and it takes only one. Then once more:</p>
<table class="steps">
<thead><tr><th>guess</th><th>its square</th><th>error</th><th>squarings to 1</th></tr></thead>
<tbody>
<tr><td>2</td><td>4 = 5 &middot; 9</td><td>9</td><td>2</td></tr>
<tr><td>2 &middot; 38 = 35</td><td>36 = 5 &middot; 40</td><td>40</td><td>1</td></tr>
<tr><td>35 &middot; 9 = 28</td><td class="result">5</td><td>1</td><td class="result">0</td></tr>
</tbody>
</table>
<p>$28 \cdot 28 = 784$, and that is $19$ times round and $5$. So $28$ is a root of $5$, and $41 - 28 = 13$ is the other.</p>
<img src="img/steps.svg" alt="the three steps on the clock with 41 hours: the guess 2 with the error 9, then 35 with the error 40, then 28 with the error 1; the squarings to 1 fall from 2 to 1 to 0"/>
<p><b>Where do $38$ and $9$ come from?</b> Take any number that has no root, here $3$. You find one after a few tries, because half of all numbers are like that. Raise it to the odd part, $3^5 = 38$. This number takes the longest way to $1$ that is possible. From it you can always make one that is just as far from $1$ as the error. If you multiply two such numbers, the result is closer to $1$.</p>
<p>So the error can only shrink, and it takes at most as many steps as $40$ has factors of two.</p>

<h3 id="cipolla">Another Way</h3>
<p>For some clocks this takes long, because the number has very many factors of two. Then there is a trick from Michele Cipolla, from 1903. Invent a new number whose square is something that has no root on the clock, just as people once invented $i$ for the root of $-1$. Calculate with it as with any other. In the end the invented part falls away, and a normal root is left.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Ask first whether there is a root.</b> Without that, the repair runs for ever, or you get nonsense.</p>
<p><b>Only for a prime number of hours.</b> If the clock has $15$ hours, a number can have four roots. If it is the product of two huge primes, nobody can find roots without knowing the two. A whole secret code is built on that.</p>
<p><b>Always check.</b> Square your answer. It costs one multiplication.</p>
<p><b>Two roots.</b> Which one do you want? People agree on something, such as the even one, or they send one extra bit.</p>
<p>In books the numbers with a root are quadratic residues. The test with the power is Euler's criterion, and the repair is the algorithm of Tonelli and Shanks.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># all on a clock with p hours, p an odd prime
has_root(a):  a^((p - 1) / 2) = 1

root(a) {
  if a has no root: return none
  if p mod 4 = 3: return a^((p + 1) / 4)

  split p - 1 into 2^s * q, q odd
  z <- a number that has no root
  c <- z^q                  # s squarings from 1
  x <- a^((q + 1) / 2)      # the guess
  t <- a^q                  # its error
  while t != 1 {
    i <- how many squarings take t to 1
    b <- c, squared s - i - 1 times
    x <- x * b
    c <- b * b
    t <- t * c              # now nearer to 1
    s <- i
  }
  return x                  # and p - x
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Enter a number and the hours of the clock. You see the guess, its error, and how many squarings the error is away from $1$ after each repair. Then take one of the large clocks. It has the same few steps.</p>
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
    catch (e) { out.textContent = 'Write whole numbers.'; return; }
    if (p < 3n || p % 2n === 0n || !sqIsPrime(p)) { out.textContent = p + ' is not an odd prime, and this works only for those.'; return; }
    a = ((a % p) + p) % p;
    const L = legendre(a, p), J = jacobi(a, p);
    let html = '<p>(' + a + ' | ' + p + ') = ' + L + ' by Euler\'s criterion, ' + J + ' by the Jacobi symbol. ';
    if (L !== 1) { out.innerHTML = html + (a === 0n ? 'The only root of 0 is 0.' : escapeHtml(String(a)) + ' has no root on a clock with ' + p + ' hours.') + '</p>'; return; }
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
  <p><label>root of <input id="sqa" value="5" size="24" onchange="sqRun()" /></label>
  <label>hours <input id="sqp" value="41" size="24" onchange="sqRun()" /></label>
  <button onClick="sqRun()">Find it</button>
  <button onClick="sqSet('7', '998244353')">998,244,353 hours</button>
  <button onClick="sqSet('2', '1000000007')">1,000,000,007 hours</button>
  <button onClick="sqSet('5', '13')">no root</button></p>
  <div id="sqout"></div>
</div>'''
further = [
 '<li>Five Number-Theoretic Algorithms - Shanks (1973), Proceedings of the Second Manitoba Conference on Numerical Mathematics, where the method was rediscovered.</li>',
 '<li>Un metodo per la risoluzione della congruenza di secondo grado - Cipolla (1903), Rendiconto dell\'Accademia delle Scienze Fisiche e Matematiche di Napoli.</li>',
 '<li><a rel="external" href="https://cr.yp.to/papers.html#sqroot">Faster Square Roots in Annoying Finite Fields</a> - Bernstein (2001), Tonelli-Shanks with tables for large powers of two.</li>',
 '<li>A Course in Computational Algebraic Number Theory - Cohen (1993), section 1.5, square roots modulo p and the Jacobi symbol.</li>',
]
page('square-roots-mod-p/index.html', 'Square Roots Modulo a Prime', body, 'cores/square-roots-mod-p.js', demo_js, demo_html, 'sqRun();', further)
