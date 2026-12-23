import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>The hash of "hello" begins with <code>2cf24dba</code>, and that of
"hallo" with <code>d3751d33</code>. One letter changed, and $128$ of the
$256$ bits are different, exactly half. Nobody can tell from the hash how
close the two words were. How do you get such chaos out of adding and
shifting bits?</p>
<p>This post describes SHA-256, the hash function standardised by NIST
in 2002 as part of the SHA-2 family (FIPS 180-2) and specified today in
FIPS 180-4. It
maps a message of any length to $256$ bits, and is designed so that
nobody can find two messages with the same hash, find a message with a
given hash, or predict anything about the hash without computing it.
It identifies files and commits, links the blocks of Bitcoin, sits
inside TLS certificates and signatures, and keys
<a href="../merkle-tree/index.html">Merkle Trees</a>. The whole function is
a few dozen lines of additions, rotations and two bit functions.</p>
<p>I like it because nothing in it is mysterious, yet after $64$ rounds of those
simple steps no one knows how to steer the output. The code here is for
learning; real systems should use a vetted library.</p>

<h3 id="padding-and-blocks">Padding and Blocks</h3>
<p>SHA-256 is a Merkle-Damgård construction: it processes the message in
$64$-byte blocks, feeding each through a compression function together
with a $256$-bit state of eight $32$-bit words. Before that the message
is padded: append a single $1$ bit, then zeros, then the message length
in bits as a $64$-bit big-endian number, so that the total is a multiple
of $512$ bits. Including the length rules out simple collisions between
messages that differ only in trailing zeros:</p>
<img src="img/padding.svg" alt="the 64 bytes of the padded block for the message abc: 61 62 63 in blue, 80 in red, zeros, and the length 0x18 in the last byte, with the last eight bytes in green" style="display: block; width: 92%; margin: 2em auto;"/>

<h3 id="the-compression-function">The Compression Function</h3>
<p>Each block becomes $16$ words $W_0, \dots, W_{15}$, expanded to $64$
by $W_t = \sigma_1(W_{t-2}) + W_{t-7} + \sigma_0(W_{t-15}) + W_{t-16}$,
where the $\sigma$ functions XOR three rotations or shifts of a word.
Then $64$ rounds update eight working words $a, \dots, h$:
$$T_1 = h + \Sigma_1(e) + \mathrm{Ch}(e, f, g) + K_t + W_t, \quad T_2 = \Sigma_0(a) + \mathrm{Maj}(a, b, c),$$
after which every word moves down one place, $e$ becomes $d + T_1$ and
$a$ becomes $T_1 + T_2$. So each round makes only two new words, and the other
six just move along.</p>
<p>$\mathrm{Ch}(e, f, g)$ picks bits of $f$ or $g$ by the
bits of $e$, $\mathrm{Maj}$ takes the majority of three bits, and the round
constants $K_t$ are the first $32$ bits of the fractional parts of the cube
roots of the first $64$ primes, numbers with no room for a hidden
trapdoor. At the end the working words are added to the state, which is
the hash after the last block.</p>
<p>Mixing addition modulo $2^{32}$ with XOR and rotation is what makes it
hard to analyse: each is easy alone, but they do not agree on what
"linear" means. After a few rounds every output bit depends on every
input bit. In the demo's tests, flipping one input bit changed on average
$128.3$ of the $256$ output bits, as for a random function.</p>

<h3 id="length-extension-and-hmac">Length Extension and HMAC</h3>
<p>The Merkle-Damgård structure has one well-known weakness: the hash
<em>is</em> the final state, so anyone who knows $\mathrm{SHA256}(m)$ and the
length of $m$ can continue hashing and compute $\mathrm{SHA256}(m \,\|\,
\text{padding} \,\|\, x)$ for any $x$ without knowing $m$. A message
authentication code made as $\mathrm{SHA256}(\text{key} \,\|\, m)$ can
therefore be forged for extended messages. HMAC (Bellare, Canetti and
Krawczyk, 1996) avoids this by hashing twice with two derived keys,
$H((k \oplus \text{opad}) \,\|\, H((k \oplus \text{ipad}) \,\|\, m))$.</p>
<p>The demo's code matched the FIPS examples, including a million
repetitions of "a", and Node's built-in SHA-256 at every message length
from $0$ to $199$ bytes, which covers all the padding cases, and on $200$
random inputs; its HMAC matched RFC 4231 and Node's HMAC.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>sha256(m) {
  H <- H0                       # 8 words
  pad m: 1 bit, zeros, 64-bit length
  for each 64-byte block {
    W[0..15] <- the block's words
    W[t] <- s1(W[t-2]) + W[t-7]
            + s0(W[t-15]) + W[t-16]
    (a..h) <- H
    for t = 0 .. 63 {
      T1 <- h + S1(e) + Ch(e,f,g) + K[t] + W[t]
      T2 <- S0(a) + Maj(a,b,c)
      (a..h) <- (T1+T2, a, b, c, d+T1, e, f, g)
    }
    H <- H + (a..h)             # word by word
  }
  return H
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can type a message and see its hash and padded blocks.
The grid shows which of the $256$ output bits change when the first bit
of the message is flipped.</p>
'''
demo_js = ESC + r'''

function shRun() {
    const text = document.getElementById('shm').value, b = utf8(text), t0 = performance.now(), h = sha256(b), ms = performance.now() - t0;
    const blocks = sha256Pad(b);
    let html = '<p style="font-family: monospace; word-break: break-all;">SHA-256 = ' + hex(h) + '</p><p>' + b.length + ' byte' + (b.length === 1 ? '' : 's') + ', ' + blocks.length + ' block' + (blocks.length === 1 ? '' : 's') + ' after padding, ' + ms.toFixed(1) + ' ms.</p>';
    if (blocks.length <= 4) html += '<p style="font-family: monospace; font-size: 0.8em;">' + blocks.map(w => [...w].map(x => x.toString(16).padStart(8, '0')).join(' ')).join('<br/>') + '</p>';
    if (b.length) {
        const c = Uint8Array.from(b); c[0] ^= 0x80;
        const h2 = sha256(c);
        let svg = '<svg viewBox="0 0 260 260" width="200" xmlns="http://www.w3.org/2000/svg">', d = 0;
        for (let i = 0; i < 256; i++) { const diff = (h[i >> 3] ^ h2[i >> 3]) >> (7 - (i & 7)) & 1; d += diff; svg += '<rect x="' + (2 + (i % 16) * 16) + '" y="' + (2 + Math.floor(i / 16) * 16) + '" width="14" height="14" fill="' + (diff ? 'red' : 'gray') + '" fill-opacity="' + (diff ? 0.8 : 0.2) + '"/>'; }
        html += svg + '</svg><p>Flipping the first bit of the message changes ' + d + ' of the 256 output bits (red).</p>';
    }
    document.getElementById('shout').innerHTML = html;
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="shm" rows="2" cols="60" oninput="shRun()">abc</textarea>
  <div id="shout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.6028/NIST.FIPS.180-4">Secure Hash Standard (SHS)</a> - NIST FIPS 180-4 (2015).</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC2104">HMAC: Keyed-Hashing for Message Authentication</a> - RFC 2104 (1997).</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC4231">Identifiers and Test Vectors for HMAC-SHA-224, -256, -384 and -512</a> - RFC 4231 (2005).</li>',
]
page('sha-256/index.html', 'SHA-256', body, 'cores/sha-256.js', demo_js, demo_html, 'shRun();', further)
