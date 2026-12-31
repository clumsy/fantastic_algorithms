import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You and a friend stand at opposite ends of a crowded room and can only shout. You want to agree on a secret number that nobody else in the room knows. It sounds
impossible, and until 1976 nearly everybody thought it was.</p>
<p>Your browser does it every time it opens a secure page. It has never met the server before, and everybody on the way can listen. A moment later both have the same secret, and with it
they encrypt all the rest.</p>
<p>Whitfield Diffie and Martin Hellman published it in 1976. Malcolm Williamson had found it a few years earlier, but he worked for a British secret service and wasn't allowed to
tell.</p>
<p>I like it because all of it is two lines of arithmetic.</p>

<h3 id="the-exchange">Two Small Numbers</h3>
<p>Alice and Bob agree on $23$ and $4$, and everybody may hear it. Then Alice thinks of a $3$ and Bob of a $7$, and these they keep to themselves.</p>
<p>Each takes the $4$ to the power of the secret, divides by $23$, and shouts what is left. What they hear, they again take to the power of their own secret:</p>
<table class="steps">
<thead><tr><th></th><th>Alice</th><th>Bob</th></tr></thead>
<tbody>
<tr><td>secret</td><td>3</td><td>7</td></tr>
<tr><td>shouts</td><td>18</td><td>8</td></tr>
<tr><td>hears</td><td>8</td><td>18</td></tr>
<tr><td>gets</td><td class="result">6</td><td class="result">6</td></tr>
</tbody>
</table>
<p>$4^3 = 64$ leaves $18$, and $4^7$ leaves $8$. Then $8^3 = 512$ leaves $6$, and $18^7$ leaves $6$ too. Now both know the $6$, and nobody has said it:</p>
<img src="img/exchange.svg" alt="Alice with secret 3 sends A = 4 to the 3 mod 23 = 18, Bob with secret 7 sends B = 4 to the 7 mod 23 = 8; Alice computes 8 to the 3 mod 23 = 6 and Bob 18 to the 7 mod 23 = 6, while Eve sees only 23, 4, 18 and 8" style="display: block; width: 90%; margin: 2em auto;"/>
<p><b>Why do both get the same?</b> Alice has $4$ to the $7$, and that to the $3$. Bob has $4$ to the $3$, and that to the $7$. Both are $4^{21}$. The order doesn't matter. In general, with the
secrets $a$ and $b$,
$$(g^b)^a = (g^a)^b = g^{ab}.$$</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>You can also do it with paint. Both agree on yellow, and everybody knows it. Alice secretly mixes in red and sends the orange that comes out. Bob mixes in blue and sends green. Then each adds the
secret colour to what has arrived. Both have yellow, red and blue, the same brown:</p>
<img src="img/paint.svg" alt="paint pots: a common yellow seen by everyone, Alice's secret red and Bob's secret blue; Alice sends orange, yellow and red, and Bob sends green, yellow and blue; Alice adds red to the green and Bob adds blue to the orange, and both get the same brown" style="display: block; width: 85%; margin: 2em auto;"/>
<p>Whoever listens has the yellow, the orange and the green. But nobody can get the red out of the orange again. Mixing is easy, and unmixing isn't.</p>

<h3 id="what-eve-can-do">What Eve Can Do</h3>
<p>Eve has heard the $23$, the $4$, the $18$ and the $8$. She wants to know Bob's secret. Which power of $4$ leaves $8$?</p>
<p><b>She can try them all.</b> The powers leave $4, 16, 18, 3, 12, 2$ and $8$. The seventh is right. With small numbers that is quick.</p>
<p><b>She can be smarter.</b> She writes down only the first few powers, with the numbers $0$ to $3$. They leave $1, 4, 16$ and $18$. Then she takes the $8$ and goes back four powers at once. That is
multiplying by $8$, and $8 \cdot 8 = 64$ leaves $18$. The $18$ is on her list, with the number $3$. So she went back $4$ and is at $3$, and the secret is $4 + 3 = 7$.</p>
<p>This is called baby-step giant-step. Of a million powers she needs only two thousand, a thousand small steps and a thousand large ones. In general it takes about twice the root.</p>
<p><b>Then make the numbers larger.</b> With $40$ bits the demo still finds the secret, after about a million steps. In practice the numbers have $2{,}048$ bits. There the root alone has $309$ digits. Better
methods are known, but they don't get there either. Alice and Bob, on the other hand, need only about $3{,}000$ multiplications, by <a href="../binary-exponentiation/index.html">Binary
Exponentiation</a>.</p>

<h3 id="choosing-the-group">Not Every Number Will Do</h3>
<p><b>The powers must go a long way round.</b> The powers of $22$ leave only $22$ and $1$ when you divide by $23$. With such a number Eve needs one try. Those of $4$ go through $11$ different
numbers before they start again.</p>
<p><b>And the length should be a prime.</b> If it is $10$, Eve can first find out the secret modulo $2$ and then modulo $5$, and that is much less work. $11$ can't be taken apart. So one looks for a
prime $q$ for which $2q + 1$ is also a prime. Here it is $11$ and $23$.</p>
<p><b>Check what you hear.</b> If somebody shouts $1$, every power of it is $1$, and your secret is no secret any more. A good program refuses such numbers.</p>
<p>You don't have to look for such numbers yourself. There are published ones that everybody uses. Today most programs take points on a curve instead, as in
<a href="../x25519/index.html">X25519</a>. There $256$ bits are enough.</p>

<h3 id="who-is-there">Who Is There?</h3>
<p>You have a secret with somebody. But with whom? Mallory may stand in the middle. To Alice she says that she is Bob, and to Bob that she is Alice. She makes one secret with each of them, reads
everything and passes it on.</p>
<p>The exchange can't help you against that. So the server signs what it shouts, for example with <a href="../rsa/index.html">RSA</a>, and your browser checks the signature.</p>
<p><b>Take a new secret every time,</b> and throw it away afterwards. If somebody has recorded everything and steals the server's key next year, it is of no use to him. This is the great advantage over sending
a secret with RSA.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># everybody knows g, p and the length q of the circle
exchange() {
  Alice: a <- secret in 2 .. q - 2
         shout A <- g^a mod p
  Bob:   b <- secret in 2 .. q - 2
         shout B <- g^b mod p
  both:  refuse 0, 1, p - 1
         and what isn't in the circle
  Alice: B^a mod p
  Bob:   A^b mod p        # the same number
}

# which power of g leaves h?
break(g, h, p, q) {
  m <- root of q, rounded up
  for j in 0 .. m - 1: list[g^j mod p] <- j
  for i in 0 .. m - 1 {
    if h is in list: return i * m + list[h]
    h <- h * g^(-m) mod p     # back m powers
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>First make a secret with numbers of $2{,}048$ bits, as in practice. Then see how long Eve needs when they are small.</p>
'''
demo_js = ESC + r'''

function dhRun() {
    const G = { p: MODP2048, q: (MODP2048 - 1n) / 2n, g: 2n }, t0 = performance.now(), a = dhKeypair(G), b = dhKeypair(G);
    const sa = dhShared(G, a.secret, b.pub), sb = dhShared(G, b.secret, a.pub), ms = performance.now() - t0;
    const short = x => { const h = x.toString(16); return h.slice(0, 24) + '… (' + h.length * 4 + ' bits)'; };
    document.getElementById('dhout').innerHTML = '<p style="font-family: monospace; font-size: 0.8em;">A = ' + short(a.pub) + '<br/>B = ' + short(b.pub) + '<br/>Alice: B^a = ' + short(sa) + '<br/>Bob:&nbsp;&nbsp; A^b = ' + short(sb) + '</p><p>' +
        (sa === sb ? 'Both have the same secret.' : 'They are different!') + ' All of it took ' + ms.toFixed(0) + ' ms.</p>';
}
function dhBreak() {
    const bits = +document.getElementById('dhb').value, out = document.getElementById('dhbreak');
    const t0 = performance.now(), H = safePrime(bits), k = dhKeypair(H), t1 = performance.now(), r = babyStepGiantStep(H.g, k.pub, H.p, H.q), t2 = performance.now();
    out.textContent = 'Everybody knows p = ' + H.p + ' and g = ' + H.g + '. Bob shouts ' + k.pub + '. After ' + r.steps.toLocaleString('en-US') + ' steps and ' + (t2 - t1).toFixed(0) + ' ms Eve has his secret ' + r.x + (r.x === k.secret ? ', and it is right' : ', and it is wrong!') + '. Two more bits double her work.';
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="dhRun()">Make a secret</button>
  <div id="dhout"></div>
  <label>with small numbers of <select id="dhb"><option>20</option><option selected>32</option><option>40</option><option>44</option></select> bits</label>
  <button onClick="dhBreak()">Find it out</button>
  <p id="dhbreak"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/TIT.1976.1055638">New Directions in Cryptography</a> - Diffie and Hellman (1976).</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC3526">More Modular Exponential (MODP) Diffie-Hellman Groups for IKE</a> - RFC 3526 (2003), the 2048-bit group.</li>',
 '<li>Class Number, a Theory of Factorization, and Genera - Shanks (1971), Proceedings of Symposia in Pure Mathematics 20, baby-step giant-step.</li>',
]
page('diffie-hellman/index.html', 'Diffie-Hellman Key Exchange', body, 'cores/diffie-hellman.js', demo_js, demo_html, 'dhRun(); dhBreak();', further)
