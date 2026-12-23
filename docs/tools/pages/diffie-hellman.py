import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You and a friend stand at opposite ends of a crowded room and can only
shout. You want to agree on a secret number that nobody else in the room
knows. It sounds impossible, and until 1976 nearly everybody thought it
was.</p>
<p>This post describes Diffie-Hellman key exchange: two parties who have
never met, talking over a channel that anyone can read, end up sharing a
secret number that the listeners cannot compute. Whitfield Diffie and
Martin Hellman published it in 1976, in the paper that started public-key
cryptography; Malcolm Williamson at GCHQ had found it a few years
earlier, in secret. Every TLS connection, SSH session and Signal message
today begins with a Diffie-Hellman exchange, usually in its
elliptic-curve form, and the shared secret becomes the key for fast
symmetric encryption.</p>
<p>I like it because the whole protocol is two lines
of arithmetic, and its security rests on the curious fact that
exponentiation modulo a prime is easy to do and hard to undo. The code
here is for learning: it is not constant-time and does not authenticate
the exchange.</p>

<h3 id="the-exchange">The Exchange</h3>
<p>Fix a large prime $p$ and a generator $g$ of a big subgroup of the
numbers modulo $p$. Alice picks a secret $a$ and sends
$A = g^a \bmod p$; Bob picks a secret $b$ and sends $B = g^b \bmod p$.
Alice computes $B^a = g^{ab}$ and Bob computes $A^b = g^{ab}$: the same
number. With toy values:</p>
<img src="img/exchange.svg" alt="Alice with secret 3 sends A = 4 to the 3 mod 23 = 18, Bob with secret 7 sends B = 4 to the 7 mod 23 = 8; Alice computes 8 to the 3 mod 23 = 6 and Bob 18 to the 7 mod 23 = 6, while Eve sees only 23, 4, 18 and 8" style="display: block; width: 90%; margin: 2em auto;"/>
<p>An eavesdropper sees $p$, $g$, $A$ and $B$. Computing $g^{ab}$ from
them is the <em>Diffie-Hellman problem</em>, and the only known way for
well-chosen groups is to solve a <em>discrete logarithm</em>, recovering
$a$ from $g^a$. Exponentiation itself is fast by
<a href="../binary-exponentiation/index.html">Binary Exponentiation</a>:
about $3{,}000$ modular multiplications for $2048$-bit numbers.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>The exchange is often explained with paint. Alice and Bob agree in
public on a common colour, yellow. Each mixes in a secret colour of their
own and sends the mixture: Alice sends orange, Bob sends green. Each then
adds their own secret colour to the mixture they received. Both end with
yellow, red and blue mixed together, the same brown. An eavesdropper has
the yellow, the orange and the green. Mixing those gives too much yellow,
and getting the red back out of the orange means unmixing paint. Mixing is
exponentiation, which is quick, and unmixing is the discrete logarithm.
Mixing in any order gives the same paint, which is why
$(g^a)^b = (g^b)^a$:</p>
<img src="img/paint.svg" alt="paint pots: a common yellow seen by everyone, Alice's secret red and Bob's secret blue; Alice sends orange, yellow and red, and Bob sends green, yellow and blue; Alice adds red to the green and Bob adds blue to the orange, and both get the same brown" style="display: block; width: 80%; margin: 2em auto;"/>

<h3 id="choosing-the-group">Choosing the Group</h3>
<p>Discrete logarithms are easy in the wrong group. If the order of $g$,
the number of distinct powers it has, is a product of small primes, the
Pohlig-Hellman method solves the logarithm one small prime at a time. So
the standard choice is a <em>safe prime</em> $p = 2q + 1$ with $q$ also
prime, and a $g$ whose order is $q$; the code finds such primes with <a href="../miller-rabin/index.html">Miller-Rabin Primality Test</a> and uses the
$2048$-bit prime of RFC 3526 for real-sized exchanges.</p>
<p>A received value
must also be checked: $0$, $1$ and $p - 1$ lie in tiny subgroups and
would force the shared secret into a handful of values, so the code
refuses anything that is not a member of the order-$q$ subgroup.</p>
<p>Even in a good group, the logarithm can be found in about $\sqrt{q}$
steps by Shanks' <em>baby-step giant-step</em>. Write the secret as
$x = im + j$ with $m = \lceil\sqrt{q}\,\rceil$; store all baby steps $g^j$
in a hash table, then walk the giant steps $h \cdot g^{-im}$ until one
lands in the table. In the demo's tests it recovered secrets in safe-prime
groups of $24$, $32$ and $40$ bits, taking about $1.3$ million steps for
$40$ bits.</p>
<p>For a $2048$-bit prime, $\sqrt{q}$ is around $2^{1023}$; the
best attacks there, number field sieves, are much faster than that but
still out of reach. Elliptic-curve groups have no known sieve, which is
why $256$-bit curves match the security of $3072$-bit primes.</p>
<p>Plain Diffie-Hellman authenticates nobody. A man in the middle can run
one exchange with Alice and another with Bob and relay everything, so
real protocols sign the exchanged values or check them against known
keys.</p>
<p>The demo's code matched Node's built-in Diffie-Hellman with the RFC
3526 group, and its Miller-Rabin test matched trial division on every
number below $3{,}000$ and rejected the Carmichael numbers that fool
Fermat's simpler test.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>exchange(p, q, g) {
  Alice: a <- random in [2, q-2];  A <- g^a mod p
  Bob:   b <- random in [2, q-2];  B <- g^b mod p
  swap A and B over the open channel
  check 1 < B < p-1 and B^q = 1 mod p (likewise A)
  Alice: s <- B^a mod p;  Bob: s <- A^b mod p
}

bsgs(g, h, p, n) {              # g^x = h, x < n
  m <- ceil(sqrt n)
  table[g^j] <- j for j = 0 .. m-1
  y <- h; f <- g^(-m)
  for i = 0 .. m-1 {
    if y in table: return i * m + table[y]
    y <- y * f
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can run an exchange in the $2048$-bit RFC 3526 group, then
generate a small safe-prime group and watch baby-step giant-step recover
a secret from the public value alone.</p>
'''
demo_js = ESC + r'''

function dhRun() {
    const G = { p: MODP2048, q: (MODP2048 - 1n) / 2n, g: 2n }, t0 = performance.now(), a = dhKeypair(G), b = dhKeypair(G);
    const sa = dhShared(G, a.secret, b.pub), sb = dhShared(G, b.secret, a.pub), ms = performance.now() - t0;
    const short = x => { const h = x.toString(16); return h.slice(0, 24) + '… (' + h.length * 4 + ' bits)'; };
    document.getElementById('dhout').innerHTML = '<p style="font-family: monospace; font-size: 0.8em;">A = ' + short(a.pub) + '<br/>B = ' + short(b.pub) + '<br/>Alice: B^a = ' + short(sa) + '<br/>Bob:&nbsp;&nbsp; A^b = ' + short(sb) + '</p><p>' +
        (sa === sb ? 'The shared secrets agree.' : 'They differ!') + ' Two key pairs and two shared secrets in ' + ms.toFixed(0) + ' ms.</p>';
}
function dhBreak() {
    const bits = +document.getElementById('dhb').value, out = document.getElementById('dhbreak');
    const t0 = performance.now(), H = safePrime(bits), k = dhKeypair(H), t1 = performance.now(), r = babyStepGiantStep(H.g, k.pub, H.p, H.q), t2 = performance.now();
    out.textContent = 'Safe prime p = ' + H.p + ' (' + bits + ' bits, found in ' + (t1 - t0).toFixed(0) + ' ms), q = ' + H.q + ', g = ' + H.g + '. Public value ' + k.pub + '; baby-step giant-step found the secret ' + r.x + (r.x === k.secret ? ' (correct)' : ' (wrong!)') + ' in ' + r.steps.toLocaleString('en-US') + ' steps and ' + (t2 - t1).toFixed(0) + ' ms. Each extra 2 bits doubles the work; 2048 bits would take about 2^1023 steps.';
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="dhRun()">Exchange in the 2048-bit group</button>
  <div id="dhout"></div>
  <label>small group of <select id="dhb"><option>20</option><option selected>32</option><option>40</option><option>44</option></select> bits</label>
  <button onClick="dhBreak()">Break it</button>
  <p id="dhbreak"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/TIT.1976.1055638">New Directions in Cryptography</a> - Diffie and Hellman (1976).</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC3526">More Modular Exponential (MODP) Diffie-Hellman Groups for IKE</a> - RFC 3526 (2003), the 2048-bit group.</li>',
 '<li>Class Number, a Theory of Factorization, and Genera - Shanks (1971), Proceedings of Symposia in Pure Mathematics 20, baby-step giant-step.</li>',
]
page('diffie-hellman/index.html', 'Diffie-Hellman Key Exchange', body, 'cores/diffie-hellman.js', demo_js, demo_html, 'dhRun(); dhBreak();', further)
