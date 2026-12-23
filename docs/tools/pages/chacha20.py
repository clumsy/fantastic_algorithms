import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Add a random number to each letter, a new one every time, and nobody can
read your message. But the other side needs the same random numbers. To send a
gigabyte you would first have to exchange a gigabyte of secrets. So let both
sides stretch a key of $32$ bytes into as much noise as they like, in exactly
the same way.</p>
<p>This post describes ChaCha20, the stream cipher Daniel J. Bernstein
published in 2008 as a variant of his Salsa20, and RFC 8439 specifies
for internet protocols. From a $256$-bit key and a $96$-bit nonce it
generates a keystream, $64$ bytes at a time, that is XORed with the
message. Together with the Poly1305 authenticator it is one of the two
cipher suites of TLS 1.3, the cipher of WireGuard, an OpenSSH cipher
as <code>chacha20-poly1305</code>, and the one phones use when they
lack AES hardware, because it is fast in plain software.</p>
<p>I like it because
a cipher this strong is twenty rounds of three operations, addition,
rotation and XOR, with no tables at all, which also makes it naturally
free of the cache-timing leaks that table-based ciphers fight. The code
here is for learning: real use needs Poly1305 or another MAC, since
encryption alone does not detect tampering.</p>

<h3 id="the-state">The State</h3>
<p>ChaCha20 arranges $16$ words of $32$ bits as a $4 \times 4$ matrix: the
constant "expand 32-byte k" in the first row, the key in the next two, and
a $32$-bit block counter and the nonce in the last. Each block of keystream
comes from the same key and nonce with the counter increased by one, so
blocks can be computed in any order and in parallel.</p>
<img src="img/state.svg" alt="the ChaCha20 state as a 4 by 4 grid: constants in the first row, key words in the second and third, counter and nonce in the fourth; on the left each column is outlined in its own colour for the column round, on the right each diagonal for the diagonal round" style="display: block; width: 92%; margin: 2em auto;"/>

<h3 id="quarter-rounds">Quarter Rounds</h3>
<p>The only mixing step is the quarter round on four words
$a, b, c, d$:
$$a \mathrel{+}= b,\ d \mathrel{\oplus}= a,\ d \lll 16;\quad c \mathrel{+}= d,\ b \mathrel{\oplus}= c,\ b \lll 12;$$
$$a \mathrel{+}= b,\ d \mathrel{\oplus}= a,\ d \lll 8;\quad c \mathrel{+}= d,\ b \mathrel{\oplus}= c,\ b \lll 7.$$
A column round applies it to the four columns, a diagonal round to the
four diagonals, and ChaCha20 alternates them for $20$ rounds. After the
columns each word knows about the others in its column, and after the
diagonals it knows about the whole grid.</p>
<p>The
additions carry between bits and the rotations move bits between
positions, so after a few rounds every output bit depends on every input
bit; averaged over $200$ random nonces, flipping one nonce bit changed
$27$ of the $512$ keystream bits after one round, $175$ after two, and
half, $256$, from three rounds on. Twenty rounds leave a large margin: published
attacks, all far beyond practical, reach seven and a half. Finally the input state is added to the
result word by word, so the keystream cannot be run backwards to the key.</p>
<p>A nonce must never be used twice with the same key: both messages would
be XORed with the same keystream, and XORing the two ciphertexts cancels
it, leaving the XOR of the plaintexts, from which text can often be
recovered. The demo's tests confirmed that leak, matched the quarter round,
block and "sunscreen" encryption vectors of RFC 8439, agreed with Node's
built-in <code>chacha20</code> on $60$ random keys, nonces, counters and
lengths, and found $1$ MiB of keystream to be $49.99\%$ ones with no
repeated $16$-byte block.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>block(key, counter, nonce) {
  s <- constants || key || counter || nonce
  x <- s
  repeat 10 times {
    QR(x, 0, 4, 8, 12); QR(x, 1, 5, 9, 13)    # columns
    QR(x, 2, 6, 10, 14); QR(x, 3, 7, 11, 15)
    QR(x, 0, 5, 10, 15); QR(x, 1, 6, 11, 12)  # diagonals
    QR(x, 2, 7, 8, 13); QR(x, 3, 4, 9, 14)
  }
  return x + s                  # word by word
}
encrypt(key, nonce, m) =
  m XOR block(key, 1, nonce) || block(key, 2, nonce) || ...
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can encrypt a message with a random key and nonce and
decrypt it back, see how many keystream bits change after each number of
rounds, and see what reusing a nonce gives away.</p>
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
    document.getElementById('ccout').innerHTML = '<p style="font-family: monospace; font-size: 0.8em; word-break: break-all;">key ' + hex(ccKey) + '<br/>nonce ' + hex(ccNonce) + '<br/>ciphertext ' + hex(c) + '</p>' +
        '<p>Decrypted: "' + escapeHtml(back) + '".</p><p>One nonce bit flipped changes, after ' + rows + '.</p>' +
        '<p>Reusing the nonce for the second message: the XOR of the two ciphertexts is the XOR of the plaintexts, so anyone who knows or guesses the second message recovers the first: "' + escapeHtml(guess) + '".</p>';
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
