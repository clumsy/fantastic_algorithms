import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Mix each letter of your message with a random number, a new one every time, and nobody can read it. But the other side needs the same random numbers. To send a gigabyte, you would first have to hand over a gigabyte of secrets.</p>
<p>So do it in another way. Both of you know a key of $32$ bytes. From this key both of you make as much noise as you like, in exactly the same way. To everyone else it looks like pure chance.</p>
<p>ChaCha20 is such a noise machine. Daniel J. Bernstein published it in 2008. Your phone probably uses it many times a day, for web pages, for the WireGuard tunnel to your office and for messages.</p>
<p>I like it because all it does is add, turn and compare bits, and nobody has come close to breaking it.</p>

<h3 id="one-letter">Hiding One Letter</h3>
<p>The letter H is the number $72$, in bits $01001000$. Take eight random bits as noise. Then compare the two, place by place. Write $0$ where they are equal, and $1$ where they differ. This is called XOR:</p>
<table class="steps">
<thead><tr><th></th><th>bits</th></tr></thead>
<tbody>
<tr><td>H</td><td>0 1 0 0 1 0 0 0</td></tr>
<tr><td>noise</td><td>1 0 1 1 0 1 0 1</td></tr>
<tr><td>you send</td><td class="result">1 1 1 1 1 1 0 1</td></tr>
<tr><td>noise again</td><td>1 0 1 1 0 1 0 1</td></tr>
<tr><td>the other side gets</td><td class="result">0 1 0 0 1 0 0 0</td></tr>
</tbody>
</table>
<p><b>The same step hides it and brings it back.</b> If you flip a bit twice, it is as before. So there is only one program, for both sides.</p>
<p><b>Without the noise nobody can say anything.</b> With other noise the same bits could be any other letter. The whole secret lies in where the noise comes from.</p>

<h3 id="the-state">Sixteen Numbers in a Square</h3>
<p>The machine makes $64$ bytes of noise at a time. It begins with a square of sixteen numbers:</p>
<img src="img/state.svg" alt="a square of four by four numbers: constants in the first row, the key in the second and third, a counter and the nonce in the fourth; on the left the columns are outlined in four colours, on the right the diagonals"/>
<p><b>The key</b> fills two rows, and only the two of you know it.</p>
<p><b>The counter</b> says which piece of noise this is, the first, the second and so on. So you can make any piece on its own, or many at the same time.</p>
<p><b>The nonce</b> is a number that you use only once. It is sent along openly. With a new nonce the same key gives completely new noise.</p>
<p><b>The first row</b> is always the same. It spells "expand 32-byte k".</p>

<h3 id="quarter-rounds">Stirring</h3>
<p>Now stir. Take the four numbers of one column, call them $a$, $b$, $c$ and $d$, and do three small things. Here they are with tiny numbers of four bits:</p>
<table class="steps">
<thead><tr><th>step</th><th>a</th><th>b</th><th>d</th></tr></thead>
<tbody>
<tr><td>start</td><td>0101</td><td>0011</td><td>1001</td></tr>
<tr><td>add b to a</td><td class="result">1000</td><td>0011</td><td>1001</td></tr>
<tr><td>XOR a into d</td><td>1000</td><td>0011</td><td class="result">0001</td></tr>
<tr><td>turn d by two places</td><td>1000</td><td>0011</td><td class="result">0100</td></tr>
</tbody>
</table>
<p>Then the same with $c$ and $d$ and with $b$, and all of that once more with other turns. In the real thing the numbers have $32$ bits and are turned by $16$, $12$, $8$ and $7$ places.</p>
<p><b>Why these three?</b> Adding carries a change to the places on its left. Turning takes it somewhere else. XOR brings it into another number. Each of them alone would be easy to undo. Together they make a mess.</p>
<p>First stir the four columns, then the four diagonals. After that every number has met every other one. Do that ten times, which makes $20$ rounds.</p>

<h3 id="how-well-it-mixes">How Well It Mixes</h3>
<p>Change a single bit of the nonce. How many of the $512$ bits of noise change?</p>
<table class="steps">
<thead><tr><th>rounds</th><th>bits that change</th></tr></thead>
<tbody>
<tr><td>1</td><td>27</td></tr>
<tr><td>2</td><td>175</td></tr>
<tr><td>3</td><td class="result">256</td></tr>
<tr><td>20</td><td class="result">256</td></tr>
</tbody>
</table>
<p>After three rounds half of all bits change. That is just what you get when you compare two rows of coin tosses. The other $17$ rounds are there to be safe. The best attacks known today get through about seven of them, and even those would take longer than the age of the universe.</p>
<p><b>One last step.</b> All the stirring can be done backwards. So at the end, add the square that you began with. Now nobody can go back, because he would have to know the key for that.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Never use a nonce twice with the same key.</b> Then two messages are hidden by the same noise. If somebody XORs the two, the noise cancels itself. What is left is one message mixed with the other. If he can guess a part of one, he reads the same part of the other. The demo shows it.</p>
<p><b>It hides, but it doesn't protect.</b> Somebody could flip a bit on the way, and you would not notice. So real programs add a seal that is checked first. The usual one is Poly1305, and the two together are called ChaCha20-Poly1305.</p>
<p><b>Don't write your own.</b> Every language has a library for it that experts have checked. Take that.</p>

<h3 id="which-one-to-take">ChaCha20 or AES?</h3>
<p>Both are safe, and web pages use both. AES is faster on processors that have special instructions for it, and most laptops have them. ChaCha20 is faster on simple chips without them.</p>
<p>It has another advantage. A simple AES program looks things up in a table, and how long that takes can give away the key. ChaCha20 has no table. Adding and turning always take the same time.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>noise(key, counter, nonce) {        # 64 bytes
  s <- first row, key, counter, nonce
  x <- s
  repeat 10 times {
    stir(x, 0, 4,  8, 12)           # columns
    stir(x, 1, 5,  9, 13)
    stir(x, 2, 6, 10, 14)
    stir(x, 3, 7, 11, 15)
    stir(x, 0, 5, 10, 15)           # diagonals
    stir(x, 1, 6, 11, 12)
    stir(x, 2, 7,  8, 13)
    stir(x, 3, 4,  9, 14)
  }
  return x + s, number by number
}

stir(x, a, b, c, d) {
  for (left, right) in (16, 12), (8, 7) {
    x[a] <- x[a] + x[b]
    x[d] <- (x[d] XOR x[a]) turned by left
    x[c] <- x[c] + x[d]
    x[b] <- (x[b] XOR x[c]) turned by right
  }
}

hide(key, nonce, message):
  message XOR (noise 1, noise 2, noise 3, ...)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type a message. The page hides it with a random key and brings it back. Below that you see how many bits change if one bit of the nonce is different. The last lines show what happens if you use the nonce for a second message as well.</p>
'''
demo_js = ESC + r'''

let ccKey = null, ccNonce = null;
const ccRand = n => { const a = new Uint8Array(n); crypto.getRandomValues(a); return a; };
function ccNew() { ccKey = ccRand(32); ccNonce = ccRand(12); ccRun(); }
function ccRun() {
    const m = utf8(document.getElementById('ccm').value), c = chacha20(ccKey, ccNonce, 1, m), back = new TextDecoder().decode(chacha20(ccKey, ccNonce, 1, c));
    const rows = [1, 2, 3, 4, 8, 20].map(r => r + ' round' + (r > 1 ? 's' : '') + ': ' + diffusion(ccKey, ccNonce, r) + ' of 512 bits').join('; ');
    const m2 = utf8(document.getElementById('ccm2').value), c2 = chacha20(ccKey, ccNonce, 1, m2), len = Math.min(c.length, c2.length);
    const xored = c.slice(0, len).map((v, i) => v ^ c2[i]), guess = new TextDecoder().decode(xored.map((v, i) => v ^ m2[i]));
    document.getElementById('ccout').innerHTML = '<p style="font-family: monospace; font-size: 0.8em; word-break: break-all;">key ' + hex(ccKey) + '<br/>nonce ' + hex(ccNonce) + '<br/>you send ' + hex(c) + '</p>' +
        '<p>The other side reads: "' + escapeHtml(back) + '".</p><p>Flip one bit of the nonce, and this many bits of noise change: after ' + rows + '.</p>' +
        '<p>If you use the same nonce for the second message, the noise cancels. Then anyone who can guess the second message reads the first one: "' + escapeHtml(guess) + '".</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>message <input id="ccm" size="40" value="meet me at the old mill at nine" oninput="ccRun()"/></label><br/>
  <label>second message, same nonce <input id="ccm2" size="30" value="the shipment arrives on tuesday" oninput="ccRun()"/></label>
  <button onClick="ccNew()">New key and nonce</button>
  <div id="ccout"></div>
</div>'''
further = [
 '<li>ChaCha, a Variant of Salsa20 - Bernstein (2008), SASC workshop.</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC8439">ChaCha20 and Poly1305 for IETF Protocols</a> - RFC 8439 (2018), the specification and its test vectors.</li>',
]
page('chacha20/index.html', 'ChaCha20', body, 'cores/chacha20.js', demo_js, demo_html, 'ccNew();', further)
