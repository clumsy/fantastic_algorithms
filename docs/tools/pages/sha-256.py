import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>The hash of "hello" begins with <code>2cf24dba</code>, and that of "hallo" with <code>d3751d33</code>. One letter changed, and $128$ of the $256$ bits are different, exactly half. Nobody can tell from the hash how close the two words were.</p>
<p>A hash is a fingerprint for data. It has always the same length, for a single word as well as for a film. If two files have the same one, they are the same file. Your computer checks with it whether a download is complete, Git finds its versions with it, and Bitcoin
ties its blocks together with it.</p>
<p>SHA-256 was made by the American security agency NSA and has been a standard since 2002. It has been attacked for more than twenty years, and it still holds.</p>
<p>I like it because nothing in it is mysterious. It is adding and shifting, $64$ times over, and still nobody can steer what comes out.</p>

<h3 id="a-tiny-hash">A Tiny Hash</h3>
<p>Make one yourself. Start with $1$. For each letter multiply by $31$, add the place of the letter in the alphabet, and keep the last three digits:</p>
<table class="steps">
<thead><tr><th></th><th>h</th><th>e</th><th>l</th><th>l</th><th>o</th></tr></thead>
<tbody>
<tr><td>add</td><td>8</td><td>5</td><td>12</td><td>12</td><td>15</td></tr>
<tr><td>now</td><td>39</td><td>214</td><td>646</td><td>38</td><td class="result">193</td></tr>
</tbody>
</table>
<p>"hello" has the hash $193$. With "hallo" you get $29$. So a single letter changes everything, as it should. For sorting words into a table this is quite good, and many programs do nearly the same.</p>
<p><b>But it is easy to cheat.</b> "boo" has the hash $193$ too. With three digits there are only a thousand different ones, so you find such a word after a few hundred tries. And even with more digits you could calculate it. Multiplying and adding can be
undone.</p>
<p>A hash for security needs three things that this one lacks: it must be long, you must not be able to go back, and nobody must find two texts with the same one.</p>

<h3 id="padding-and-blocks">First Cut It into Pieces</h3>
<p>SHA-256 works like the tiny hash. It has a state, and it stirs in one piece of the text after the other. But the state has $256$ bits, and each piece is $64$ letters long.</p>
<p><b>The last piece has to be full.</b> So the text gets a single $1$, then zeros, and at the very end its own length. This is "abc":</p>
<img src="img/padding.svg" alt="the 64 bytes of the padded block for the message abc: 61 62 63 in blue, 80 in red, zeros, and the length 0x18 in the last byte, with the last eight bytes in green" style="display: block; width: 90%; margin: 2em auto;"/>
<p><b>Why the length?</b> Without it "abc" and "abc" with some zeros at the end could become the same piece, and then they would have the same hash.</p>

<h3 id="the-compression-function">Then Stir It 64 Times</h3>
<p>The state is eight words with $32$ bits each. They stand in a row. In every round six of them only move on by one place, and two are made anew. Into the new ones go a bit of the text, a constant, and a mixture of the others.</p>
<p><b>The mixture is made of very simple things.</b></p>
<ul>
<li>Turn a word round by some places, and combine it with itself. So each bit gets to many places.</li>
<li>Let one word choose. Where it has a $1$, take the bit of the second word, and where it has a $0$, that of the third.</li>
<li>Let three words vote. Each place gets the bit that at least two of them have.</li>
<li>Add it all up, and forget what doesn't fit into $32$ bits.</li>
</ul>
<p><b>How fast does it spread?</b> Take "hello" and "hallo" again and count in how many of the $256$ bits their states differ after each round:</p>
<table class="steps">
<thead><tr><th>round</th><th>different bits</th></tr></thead>
<tbody>
<tr><td>1</td><td>2</td></tr>
<tr><td>2</td><td>16</td></tr>
<tr><td>3</td><td>48</td></tr>
<tr><td>4</td><td>73</td></tr>
<tr><td>6</td><td>116</td></tr>
<tr><td>12</td><td class="result">129</td></tr>
<tr><td>64</td><td>116</td></tr>
</tbody>
</table>
<p>After six rounds there is nothing left to see. About half of the bits are different, as if the two had nothing to do with each other. The other $58$ rounds are there for safety.</p>

<h3 id="why-you-cant-go-back">Why You Can't Go Back</h3>
<p><b>Each step alone is harmless.</b> Turning and combining bits is like a system of equations, which a computer solves at once. Adding is easy to undo as well. But the two don't fit together. When you add, a carry runs from one place to the next, and the equations know nothing of
carries. After a few rounds nobody can untangle it.</p>
<p><b>At the end the old state is added.</b> Even if somebody could run the $64$ rounds backwards, he would need to know the state at the start, and that is just what he is looking for.</p>
<p><b>The constants hide nothing.</b> They are the first digits of the cube roots of the first $64$ primes. The authors could have written any numbers there, and everybody would have asked why just those.</p>
<p><b>So only trying is left.</b> To find a text for a given hash takes about $2^{256}$ tries. To find any two texts with the same hash takes $2^{128}$, because of the
<a href="../pigeonhole/index.html">Birthday Paradox</a>. Both are far out of reach for all the computers in the world.</p>

<h3 id="length-extension-and-hmac">What to Watch Out For</h3>
<p><b>Don't store passwords with it.</b> It is too fast. A graphics card tries billions of passwords in a second. For passwords there are functions that are slow on purpose, such as Argon2 or bcrypt.</p>
<p><b>Don't just put a key in front.</b> You and I share a key, and I want to prove that a message is from me. So I send the hash of the key and the message together. That is a mistake. The hash is the whole state after the last piece. Anybody can go on stirring from there and append something
to my message, without knowing the key.</p>
<p>The cure is called HMAC. It hashes twice, the second time with the first result. Then nobody sees the state any more.</p>
<p><b>A hash alone doesn't prove who sent something.</b> If somebody can exchange the file on a web page, he can also exchange the hash beside it. For that you need a signature, as in <a href="../rsa/index.html">RSA</a>.</p>
<p><b>Take a library.</b> The code here is for learning. If you have many pieces and want to check single ones, take a <a href="../merkle-tree/index.html">Merkle Tree</a>.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>sha256(text) {
  H <- eight fixed words
  add a 1, zeros and the length to text
  for each piece of 64 bytes {
    W[0 .. 15] <- its words
    for t in 16 .. 63 {
      W[t] <- mix1(W[t-2]) + W[t-7]
              + mix0(W[t-15]) + W[t-16]
    }
    (a, b, c, d, e, f, g, h) <- H
    for t in 0 .. 63 {
      T1 <- h + turn1(e) + choose(e, f, g)
              + K[t] + W[t]
      T2 <- turn0(a) + vote(a, b, c)
      # six move on, two are new
      (a, b, c, d, e, f, g, h)
        <- (T1 + T2, a, b, c, d + T1, e, f, g)
    }
    H <- H + (a, b, c, d, e, f, g, h)
  }
  return H
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type something, and look at its hash. The squares are the $256$ bits. The red ones change when a single bit of your text is different.</p>
'''
demo_js = ESC + r'''

function shRun() {
    const text = document.getElementById('shm').value, b = utf8(text), t0 = performance.now(), h = sha256(b), ms = performance.now() - t0;
    const blocks = sha256Pad(b);
    let html = '<p style="font-family: monospace; word-break: break-all;">SHA-256 = ' + hex(h) + '</p><p>' + b.length + ' byte' + (b.length === 1 ? '' : 's') + ', ' + blocks.length + ' piece' + (blocks.length === 1 ? '' : 's') + ' to stir in.</p>';
    if (blocks.length <= 4) html += '<p style="font-family: monospace; font-size: 0.8em;">' + blocks.map(w => [...w].map(x => x.toString(16).padStart(8, '0')).join(' ')).join('<br/>') + '</p>';
    if (b.length) {
        const c = Uint8Array.from(b); c[0] ^= 0x80;
        const h2 = sha256(c);
        let svg = '<svg viewBox="0 0 260 260" width="200" xmlns="http://www.w3.org/2000/svg">', d = 0;
        for (let i = 0; i < 256; i++) { const diff = (h[i >> 3] ^ h2[i >> 3]) >> (7 - (i & 7)) & 1; d += diff; svg += '<rect x="' + (2 + (i % 16) * 16) + '" y="' + (2 + Math.floor(i / 16) * 16) + '" width="14" height="14" fill="' + (diff ? 'red' : 'gray') + '" fill-opacity="' + (diff ? 0.8 : 0.2) + '"/>'; }
        html += svg + '</svg><p>If the first bit of the text is different, ' + d + ' of the 256 bits change.</p>';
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
