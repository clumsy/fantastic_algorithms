import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You open the page of your bank in a café. Your computer and the bank have never met before. Everybody in the café can listen. Still, after two short messages both of them know a secret that nobody else knows.</p>
<p>The classic way to do this is <a href="../diffie-hellman/index.html">the exchange of Diffie and Hellman</a>. It works with very large numbers. Today each message would have $768$ letters and digits, about ten lines.</p>
<p>With X25519 it is a single line of $64$, and it is just as hard to break. The numbers are replaced by places on a curve.</p>
<p>Your browser does it all day long. So do Signal, WhatsApp, WireGuard and the program with which people log in to servers.</p>
<p>I like it because everybody can see where you begin and where you land. They only don't know how often you hopped.</p>

<h3 id="the-curve">Eleven Places</h3>
<p>Begin with a very small one. There are eleven places, and one of them is called home. The others have a number from $1$ to $10$. A hop from place $1$ takes you to $2$, then to $3$ and so on. After $10$ comes home, and you start again.</p>
<p>In truth nobody sees these numbers. They only see where a place lies, two coordinates. On the right are the ten places of a small curve, with the numbers written beside them:</p>
<img src="img/curve.svg" alt="left: a smooth curve with a line through two of its points P and Q, which meets it at a third point, and the mirror image of that one below, called P + Q; right: ten places scattered over a square of 43 by 43, numbered 1 to 10 in the order of the hops, which looks random"/>
<p>Alice thinks of a number, $5$. She hops five times and lands at $(41, 10)$. Bob thinks of $3$ and lands at $(16, 31)$. They tell each other these two places, and everybody may listen.</p>
<p>Now each takes the place of the other as the size of a hop:</p>
<table class="steps">
<thead><tr><th></th><th>hops</th><th>size</th><th>on the way</th><th>lands at</th></tr></thead>
<tbody>
<tr><td>Alice</td><td>5</td><td>Bob's, 3</td><td>3, 6, 9, 1</td><td class="result">4</td></tr>
<tr><td>Bob</td><td>3</td><td>Alice's, 5</td><td>5, 10</td><td class="result">4</td></tr>
</tbody>
</table>
<p>Both land at place $4$, which is $(15, 28)$. That is their secret. It has to be the same place, because $5$ hops of size $3$ are as far as $3$ hops of size $5$.</p>
<p>And the listener? He knows $(41, 10)$ and $(16, 31)$. To get any further he would have to find out how many hops lead there. With eleven places he simply tries. The real curve has about as many places as a number with $76$ digits, and nobody can try that.</p>

<h3 id="how-to-hop">How to Hop</h3>
<p>How do you get from two places to the next, if you don't see the numbers? Look at the left picture. Draw a line through $P$ and $Q$. It meets the curve in exactly one more point. Take its mirror image below, and that is $P + Q$.</p>
<p>It looks like a game, but it follows the rules of adding. The order doesn't matter, and you can put brackets where you like. So it is the same if you hop one by one or in large steps.</p>
<p>The small curve does the same on a <a href="../modular-inverse/index.html">clock with $43$ hours</a>. The formulas are those of the line, only the smooth shape is gone. That is good, because in a smooth picture you could see how far somebody has gone.</p>

<h3 id="the-montgomery-ladder">Many Hops at Once</h3>
<p>The real secret is a number with $76$ digits. Alice can't hop that often either. She doubles. From place $1$ she gets to $2$, then to $4$, to $8$ and so on, and with $255$ steps she is there. The way back has no such shortcut, as far as anybody knows.</p>
<p>There is one danger left. Somebody with a stopwatch could notice that some steps take longer than others, and read the secret from that. So you do the same work in each step. You always remember two places, one right after the other. In each step you double one of them and add the two.</p>
<p>Take $6$, which is $110$ in bits. Begin at home and at $1$:</p>
<table class="steps">
<thead><tr><th>bit</th><th>first</th><th>second</th></tr></thead>
<tbody>
<tr><td></td><td>0</td><td>1</td></tr>
<tr><td>1</td><td>0 + 1 = 1</td><td>1 + 1 = 2</td></tr>
<tr><td>1</td><td>1 + 2 = 3</td><td>2 + 2 = 4</td></tr>
<tr><td>0</td><td class="result">3 + 3 = 6</td><td>3 + 4 = 7</td></tr>
</tbody>
</table>
<p>For a $1$ the second is doubled, for a $0$ the first. It is one doubling and one sum each time, so from outside all steps look the same. You don't even need both coordinates. The first one is enough, and that is why the key is so short.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you want to do:</p>
<ul>
<li><b>Two computers need a common secret.</b> Take this. It is the usual choice today.</li>
<li><b>You want to sign something.</b> The same curve is used for that too, but the method is a different one, Ed25519.</li>
<li><b>The secret must be safe for decades.</b> A large quantum computer could count the hops one day. So browsers now combine X25519 with <a href="../learning-with-errors/index.html">a method from lattices</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't write it yourself.</b> The code here is for learning only. It takes a different time for different secrets, which is exactly what must not happen. Every system has a tested library for it.</p>
<p><b>You don't know who you are talking to.</b> Somebody in the middle can do the exchange with both of you. So the bank also has to prove who it is, with a certificate.</p>
<p><b>The place isn't the key yet.</b> Put it through <a href="../sha-256/index.html">a hash</a> first, together with both messages. What comes out is the key for the <a href="../chacha20/index.html">encryption</a>.</p>
<p><b>A new secret each time.</b> Then nobody can read old messages, even if your computer is stolen later.</p>
<p>In books the curve is $y^2 = x^3 + 486662 x^2 + x$, on a clock with $2^{255} - 19$ hours. Daniel J. Bernstein proposed it in 2006 and called it Curve25519. The two places at once are the Montgomery ladder, after Peter Montgomery, who described it in 1987.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># places without numbers, only add and double
hop(secret, place) {
  a <- home; b <- place      # b is one ahead of a
  for each bit of secret, the highest first {
    if the bit is 1: a <- a + b; b <- b + b
    else:            b <- a + b; a <- a + a
  }
  return a
}

exchange() {
  Alice sends A = hop(her secret, start)
  Bob sends   B = hop(his secret, start)
  Alice has hop(her secret, B)
  Bob has   hop(his secret, A)     # the same place
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the real curve. Change one digit in Alice's secret and look at what she sends. Nothing of the old place is left, and still both arrive at the same secret.</p>
'''
demo_js = ESC + r'''

const rand32 = () => { const a = new Uint8Array(32); crypto.getRandomValues(a); return a; };
const fromHex32 = h => { h = h.trim().toLowerCase(); if (!/^[0-9a-f]{64}$/.test(h)) return null; return Uint8Array.from(h.match(/../g), x => parseInt(x, 16)); };
function ecNew() { document.getElementById('eca').value = hex(rand32()); document.getElementById('ecb').value = hex(rand32()); ecRun(); }
function ecRun() {
    const a = fromHex32(document.getElementById('eca').value), b = fromHex32(document.getElementById('ecb').value), out = document.getElementById('ecout');
    if (!a || !b) { out.textContent = 'A secret has 64 characters, digits and the letters a to f.'; return; }
    const t0 = performance.now(), A = x25519Base(a), B = x25519Base(b), sa = x25519(a, B), sb = x25519(b, A), ms = performance.now() - t0;
    out.innerHTML = '<p style="font-family: monospace; font-size: 0.8em; word-break: break-all;">Alice sends: ' + hex(A) + '<br/>Bob sends: ' + hex(B) + '<br/>Alice gets: ' + hex(sa) + '<br/>Bob gets: ' + hex(sb) + '</p><p>' +
        (hex(sa) === hex(sb) ? 'Both have the same secret' : 'They differ (!)') + ', after four long hops in ' + ms.toFixed(0) + ' ms.</p>';
}
function ecVector() {
    const r = x25519(fromHex32('a546e36bf0527c9d3b16154b82465edd62144c0ac1fc5a18506a2244ba449ac4'), fromHex32('e6db6867583030db3594c1a424b15f7c726624ec26b3353b10a903a6d0ab1c4c'));
    document.getElementById('ecvec').textContent = 'The example in the standard should give c3da5537… and gives ' + hex(r) + (hex(r) === 'c3da55379de9c6908e94ea4df28d084f32eccf03491c71f754b4075577a28552' ? ', as expected.' : ', which is wrong.');
}
'''
demo_html = r'''
<div id="demo">
  <label style="display: block;">Alice's secret <input id="eca" size="66" style="font-family: monospace; font-size: 0.75em;" oninput="ecRun()"/></label>
  <label style="display: block;">Bob's secret <input id="ecb" size="66" style="font-family: monospace; font-size: 0.75em;" oninput="ecRun()"/></label>
  <button onClick="ecNew()">New secrets</button>
  <button onClick="ecVector()">Example from the standard</button>
  <div id="ecout"></div>
  <p id="ecvec" style="font-family: monospace; font-size: 0.8em; word-break: break-all;"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/11745853_14">Curve25519: New Diffie-Hellman Speed Records</a> - Bernstein (2006).</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC7748">Elliptic Curves for Security</a> - RFC 7748 (2016), X25519 and its test vectors.</li>',
 '<li><a rel="external" href="https://doi.org/10.1090/S0025-5718-1987-0866113-7">Speeding the Pollard and Elliptic Curve Methods of Factorization</a> - Montgomery (1987), the curves and the ladder.</li>',
]
page('x25519/index.html', 'X25519: Elliptic-Curve Diffie-Hellman', body, 'cores/x25519.js', demo_js, demo_html, 'ecNew(); ecVector();', further)
