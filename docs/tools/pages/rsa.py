import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Publish the numbers $33$ and $3$. Whoever wants to send you the number $4$ computes $4 \cdot 4 \cdot 4 = 64$, divides by
$33$ and sends you what is left, $31$. You know one more number, $7$. So you compute $31^7$, divide by $33$, and $4$ is left.
There it is again.</p>
<p>Everybody may see the $33$, the $3$ and the $31$. To find the $7$ you have to know that $33$ is $3 \cdot 11$. That is easy
here. With $600$ digits nobody can do it.</p>
<p>This is RSA, found by Ron Rivest, Adi Shamir and Leonard Adleman in 1977. Clifford Cocks had the same idea in 1973, but he worked
for a British secret service, and nobody heard of it until 1997. RSA signs software updates and certificates, and for decades
it carried the keys of nearly every secure web page.</p>
<p>I like it because a theorem from 1640 is all it takes to see why it works.</p>

<h3 id="round-in-circles">Round in Circles</h3>
<p>Take the powers of $4$, and divide each of them by $33$. You only need what is left over. For the next power, multiply that by
$4$ again:</p>
<table class="steps">
<thead><tr><th>power</th><th>times 4</th><th>left over</th></tr></thead>
<tbody>
<tr><td>1</td><td></td><td>4</td></tr>
<tr><td>2</td><td>16</td><td>16</td></tr>
<tr><td>3</td><td>64</td><td>31</td></tr>
<tr><td>4</td><td>124</td><td>25</td></tr>
<tr><td>5</td><td>100</td><td class="result">1</td></tr>
<tr><td>6</td><td>4</td><td>4</td></tr>
</tbody>
</table>
<p>After the $1$ everything starts again. The powers go round in a circle of five steps. The powers of $2$ need ten steps for one
round, and those of $10$ only two. But the length of every circle goes into ten. So ten steps later, every number is back
where it was.</p>
<p><b>Now write the powers of $4$ in rows of ten.</b> All the rows are the same. The first power is the message, and the third is
what is sent, $31$. Take the $7$th power of that, and you have the $21$st power of $4$, because $3 \cdot 7 = 21$. It stands right
below the first:</p>
<img src="img/rows.svg" alt="the powers 1 to 30 of 4, divided by 33, in three equal rows of ten: 4 16 31 25 1 4 16 31 25 1; the first is the message 4, the third is sent, 31, and power 21, at the start of the third row, is 4 again" style="display: block; width: 90%; margin: 2em auto;"/>
<p><b>That is why it is $7$.</b> $3 \cdot 7$ is one more than two rounds of ten. It works for every other message in the same way.
$2$ is sent as $8$, $7$ as $13$ and $8$ as $17$, and the $7$th power brings each of them back.</p>
<p>If you don't know the ten, you can't find the $7$. And nobody tells you the ten.</p>

<h3 id="where-the-ten-comes-from">Where the Ten Comes From</h3>
<p>Divide by $11$ and not by $33$. Then Fermat's little theorem says that the $10$th power of a number leaves $1$, unless $11$ divides
it. For every prime $p$ it is the power $p - 1$.</p>
<p>Divide by $3$, and it is the $2$nd power. So the $10$th leaves $1$ as well, because $10$ is five rounds of $2$.</p>
<p><b>Put them together.</b> Take $1$ away from the $10$th power, and both $3$ and $11$ divide the rest. Then $33$ divides it
too. The ten is the smallest number into which both $2$ and $10$ fit. To find it you need the $2$ and the $10$, and for those
you need the primes.</p>
<p><b>And what about $6$?</b> $3$ fits into $6$, so no power of it ever leaves $1$. But it comes back all the same. Divided by $3$ it
leaves $0$, before and after, and divided by $11$ it goes round like the others.</p>
<p><b>In general</b> take two primes $p$ and $q$, and let $n = pq$. The length of the circle is
$\lambda = \operatorname{lcm}(p - 1, q - 1)$, the least common multiple. Choose a number $e$ that has no common divisor with $\lambda$, and
find a $d$ with
$$e d = 1 + k \lambda \quad \text{for some whole number } k.$$
A message $m$ is sent as $m^e$. Its $d$-th power is $m^{ed} = m \cdot (m^{\lambda})^k$, and that leaves $m \cdot 1^k = m$.</p>
<p><b>How do you find $d$?</b> With the <a href="../extended-euclid/index.html">Extended Euclidean Algorithm</a>. It pays $1$ with
coins of $3$ and $10$: $7 \cdot 3 - 2 \cdot 10 = 1$. There is the $7$.</p>

<h3 id="real-keys">Real Keys</h3>
<p>In a real key $n$ has at least $2{,}048$ bits, which is $617$ digits. Each of the primes has about half of them. To find one, try random
numbers with the <a href="../miller-rabin/index.html">Miller-Rabin Primality Test</a> until one passes.</p>
<p>For $e$ nearly everybody takes $65{,}537$. It is $2^{16} + 1$, so to encrypt you multiply only $17$ times. The secret $d$ is about as
long as $n$, and decrypting takes some $3{,}000$ multiplications.</p>
<p><b>How safe is it?</b> The largest $n$ of this kind that anybody has split in public has $896$ bits. That was in September 2026, and it
took ten days on up to $2{,}048$ graphics processors. By the usual estimate, $2{,}048$ bits take billions of times as much work.</p>
<p>Whoever knows $d$ can also split $n$. But perhaps one can read messages without either. Nobody has found a way, and nobody has
proved that there is none.</p>
<p>A large quantum computer could split $n$ with Shor's algorithm. This is why people are moving to other methods, such as
<a href="../lamport-signatures/index.html">Lamport and Merkle Signatures</a> and those based on
<a href="../learning-with-errors/index.html">Learning with Errors</a>.</p>

<h3 id="decrypting-in-two-halves">Decrypting in Two Halves</h3>
<p>You know the primes, so you can save work. Divide the $31$ that you received by each of them: by $3$ it leaves $1$, and by $11$ it
leaves $9$.</p>
<p><b>Decrypt each part alone.</b> $1^7$ leaves $1$ when divided by $3$. $9^7$ leaves $4$ when divided by $11$. Which number below $33$
leaves $1$ and $4$? It is $4$, the message. The <a href="../chinese-remainder/index.html">Chinese Remainder Theorem</a> finds it
without searching.</p>
<p>With real keys the numbers are half as long, and so are the powers, because each part has a shorter circle. Then one
part is about an eighth of the work, and both together are a quarter. The code of the demo got $2.9$ times faster with this.</p>
<p><b>Check the result.</b> If your computer makes a mistake in one of the parts, a wrong result comes out that is still right
for the other prime. Whoever gets to see it can work out your primes with a single greatest common divisor. This is a real attack,
found at Bellcore in 1996, and good programs check every result before they give it away.</p>

<h3 id="signing">Signing</h3>
<p>Now turn it round. Take the $7$th power first, which only you can do. For the message $4$ it leaves $16$. Send both numbers. Everybody
can take the $3$rd power of $16$, and $4$ is left. So the $16$ must come from you.</p>
<p>In practice you sign a <a href="../sha-256/index.html">SHA-256</a> of the message, and not the message itself. Then it may be
as long as you like.</p>

<h3 id="why-plain-rsa-isnt-enough">Why Plain RSA Isn't Enough</h3>
<p><b>You can guess.</b> The $4$ is always sent as $31$. Whoever thinks that you were sent a $4$ encrypts a $4$ with your public
key and compares.</p>
<p><b>You can change a message without reading it.</b> Somebody takes the $31$ on its way, multiplies it by $8$, and sends on
what is left, $17$. You decrypt it and get $8$, twice the message. It works because $8$ is $2^3$, so
$2^3 \cdot 4^3 = 8^3$. If the message was an amount of money, that is bad.</p>
<p><b>The cure is called OAEP.</b> Before encrypting, mix the message with random numbers. Then it looks different every time.
Mix in a few bytes that are always the same as well. If they aren't there after decrypting, somebody has changed something, and you throw
it all away. Mihir Bellare and Phillip Rogaway found this in 1994.</p>
<p>The keys that the demo makes work together with OpenSSL. Each side could read what the other one had encrypted, and when one bit was
changed, the message was thrown away all $30$ times. Still, the code is for learning. A real program must also take the same time
for every key, so that nobody can read the key off a clock.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>make_key() {
  p, q <- two random primes
  n <- p * q
  e <- 65537
  # length of the circle
  L <- lcm(p - 1, q - 1)
  # so that e * d is 1 more than a multiple of L
  d <- inverse of e modulo L
}

encrypt(m) = m^e mod n
decrypt(c) = c^d mod n

# the same in two halves
decrypt_fast(c) {
  m1 <- c^(d mod (p - 1)) mod p
  m2 <- c^(d mod (q - 1)) mod q
  # the number that leaves m1 and m2
  h <- (m1 - m2) * (inverse of q modulo p) mod p
  return m2 + q * h
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Take the small numbers from above, or primes of your own, and send a message.</p>
<p>Then make a real key. The text is encrypted twice with OAEP, and the two results have nothing in common. At the
end plain RSA is tricked: a number is doubled by somebody who can't read it.</p>
'''
demo_js = ESC + r'''

function rsToy() {
    const out = document.getElementById('rstoy'), [p, q, e, m] = ['rsp', 'rsq', 'rse', 'rsmsg'].map(i => { const t = document.getElementById(i).value.trim(); return /^\d{1,9}$/.test(t) ? BigInt(t) : -1n; });
    if ([p, q, e, m].includes(-1n)) { out.textContent = 'Whole numbers with at most nine digits, please.'; return; }
    if (!isProbablePrime(p) || !isProbablePrime(q) || p === q) { out.textContent = 'p and q must be two different primes.'; return; }
    const n = p * q, L = (p - 1n) * (q - 1n) / gcd(p - 1n, q - 1n);
    if (e < 2n || gcd(e, L) !== 1n) { out.textContent = 'The circle has ' + L + ' steps. Choose an e from 2 on that has no common divisor with ' + L + '.'; return; }
    if (m >= n) { out.textContent = 'The message must be less than ' + n + '.'; return; }
    const d = egcdInv(e, L), c = modPow(m, e, n), pw = (a, b) => a + '<sup>' + b + '</sup>';
    out.innerHTML = 'Public are n = ' + n + ' and e = ' + e + '. The circle has ' + L + ' steps, and d = ' + d + ', because ' + e + ' · ' + d + ' = ' + (e * d) + ' = ' + (e * d / L) + ' · ' + L + ' + 1.<br/>'
        + pw(m, e) + ' leaves <b>' + c + '</b>. That is sent. ' + pw(c, d) + ' leaves <b>' + modPow(c, d, n) + '</b>.';
}

let rsK = null;
function rsGen() {
    const bits = +document.getElementById('rsb').value, t0 = performance.now();
    rsK = rsaKeygen(bits);
    document.getElementById('rsk').textContent = bits + '-bit key, made in ' + (performance.now() - t0).toFixed(0) + ' ms: n = ' + rsK.n.toString(16).slice(0, 32) + '… , e = ' + rsK.e + '.';
    rsRun();
}
function rsRun() {
    if (!rsK) return;
    const out = document.getElementById('rsout'), msg = utf8(document.getElementById('rsm').value);
    let html;
    try {
        const c1 = oaepEncrypt(rsK, msg), c2 = oaepEncrypt(rsK, msg), t0 = performance.now(), back = oaepDecrypt(rsK, c1), ms = performance.now() - t0;
        const bad = Uint8Array.from(c1); bad[5] ^= 1; let rej = false; try { oaepDecrypt(rsK, bad); } catch (e) { rej = true; }
        html = '<p style="font-family: monospace; font-size: 0.8em; word-break: break-all;">c = ' + hex(c1).slice(0, 64) + '…<br/>again = ' + hex(c2).slice(0, 64) + '…</p><p>Decrypted in ' + ms.toFixed(0) + ' ms: "' + escapeHtml(new TextDecoder().decode(back)) + '". With one bit changed, the message is ' + (rej ? 'thrown away' : 'accepted (!)') + '.</p>';
    } catch (e) { html = '<p>The text is too long. A key of ' + rsK.n.toString(2).length + ' bits takes at most ' + (byteLen(rsK.n) - 66) + ' bytes.</p>'; }
    const m = BigInt(document.getElementById('rsx').value || '0'), c = rsaEncrypt(rsK, m), c2 = malleate(rsK, c, 2n);
    html += '<p>Plain RSA: ' + m + ' is encrypted, and on its way somebody multiplies it by 2<sup>e</sup>. It decrypts to ' + rsaDecryptCRT(rsK, c2) + '.</p>';
    out.innerHTML = html;
}
'''
demo_html = r'''
<div id="demo">
  <label>p <input id="rsp" size="4" value="3" oninput="rsToy()"/></label>
  <label>q <input id="rsq" size="4" value="11" oninput="rsToy()"/></label>
  <label>e <input id="rse" size="4" value="3" oninput="rsToy()"/></label>
  <label>message <input id="rsmsg" size="4" value="4" oninput="rsToy()"/></label>
  <p id="rstoy"></p>
  <label>key size <select id="rsb"><option>512</option><option selected>1024</option><option>2048</option></select></label>
  <button onClick="rsGen()">Make a real key</button>
  <p id="rsk"></p>
  <label>text <input id="rsm" size="30" value="attack at dawn" oninput="rsRun()"/></label>
  <label>number <input id="rsx" size="8" value="1000" oninput="rsRun()"/></label>
  <div id="rsout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/359340.359342">A Method for Obtaining Digital Signatures and Public-Key Cryptosystems</a> - Rivest, Shamir and Adleman (1978).</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC8017">PKCS #1: RSA Cryptography Specifications Version 2.2</a> - RFC 8017 (2016), OAEP and MGF1.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BFb0053428">Optimal Asymmetric Encryption</a> - Bellare and Rogaway (Eurocrypt 1994, published 1995).</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/3-540-69053-0_4">On the Importance of Checking Cryptographic Protocols for Faults</a> - Boneh, DeMillo and Lipton (1997), the fault attack on CRT.</li>',
]
page('rsa/index.html', 'RSA', body, 'cores/rsa.js', demo_js, demo_html, 'rsToy(); rsGen();', further)
