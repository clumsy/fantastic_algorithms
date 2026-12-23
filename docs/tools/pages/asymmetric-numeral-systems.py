import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Write a $7$ after $123$, and you have $1237$. The number has grown tenfold, and the
last digit can be read off again at any time. Now suppose that nearly all your digits
are zeros. Isn't it a waste that a $0$ takes as much room as a $7$? What if a common
digit made the number only a little larger, and a rare one a lot?</p>
<p>This post describes asymmetric numeral systems (ANS), Jarek Duda's entropy coder of 2009, in its range form, rANS. Like
<a href="../arithmetic-coding/index.html">Arithmetic Coding</a>, it spends $\log_2(1/p)$ bits on a symbol of probability $p$, fractions of a bit
included, so a symbol that is right $99\%$ of the time costs $0.015$ bits instead of the whole bit that <a href="../huffman-coding/index.html">Huffman Coding</a> needs. Unlike arithmetic coding, it keeps a single integer of state and decodes a symbol with one table lookup, one multiplication and a shift,
as fast as Huffman decoding. That combination is why Facebook's Zstandard, Apple's LZFSE, JPEG XL and many game and video codecs switched to it
within a few years.</p>
<p>I like it because it is positional notation, the way digits pack a number, generalised so that each digit can take a
different amount of room.</p>

<h3 id="a-number-that-holds-the-message">A Number That Holds the Message</h3>
<p>Appending a decimal digit $d$ to a number $x$ gives $10x + d$: the number grows by a factor $10$, about $3.3$ bits, and $x \bmod 10$ reads the
digit back.</p>
<p>ANS does this with digits of different widths. Split the range $0 \dots M - 1$ into slots, giving symbol $s$ a block of $f_s$ of them
starting at $c_s$, in proportion to its probability $f_s / M$. To encode $s$,
$$x \leftarrow M \lfloor x / f_s \rfloor + (x \bmod f_s) + c_s,$$
which multiplies $x$ by about $M / f_s$, adding $\log_2(M / f_s)$ bits: few for a frequent symbol, many for a rare one. To decode, $x \bmod M$ falls
in the slot block of the last symbol encoded, which identifies it, and the formula runs backwards:
$x \leftarrow f_s \lfloor x / M \rfloor + (x \bmod M) - c_s$. In the figure, $M = 16$ and the state is $1000$. The
rare $c$, with $2$ slots from $14$, gives $16 \cdot 500 + 0 + 14 = 8014$. The common $a$, with $9$ slots from $0$, gives
only $16 \cdot 111 + 1 = 1777$:</p>
<img src="img/slots.svg" alt="sixteen slots shared by three symbols, a with 9, b with 5 and c with 2; encoding c into the state 1000 gives 8014, adding 3 bits, and its remainder modulo 16 is 14, a slot of c; encoding a instead gives 1777, adding 0.83 bits, with remainder 1, a slot of a" style="display: block; width: 85%; margin: 2em auto;"/>
<p>The decoder recovers symbols in the opposite order from the encoder, a stack, so the encoder runs over the message backwards and the decoder
forwards.</p>

<h3 id="keeping-the-state-small">Keeping the State Small</h3>
<p>The state cannot grow forever. rANS keeps it in the interval $[L, 256L)$ with $L = 2^{23}$: before encoding a symbol, the encoder moves the
low byte of $x$ to the output while $x$ is too large for the step to stay below $256L$; after decoding one, the decoder shifts input bytes into $x$
while it is below $L$. The two are exact mirrors, so the decoder reads back exactly the bytes the encoder wrote, in reverse, and all arithmetic fits
in 32 bits. Probabilities are quantised to $M = 4096$ slots, which costs a little for very skewed sources.</p>
<p>In the demo's tests, binary sources with $p = 0.5$, $0.9$ and $0.99$ took $1.0001$, $0.4716$ and $0.0822$ bits per symbol against entropies
of $1.0000$, $0.4715$ and $0.0821$, where Huffman needs a whole bit each; English-like letters took $4.169$ bits against an entropy of $4.169$ and
Huffman's $4.199$. A million letters encoded in about $25$ ms and decoded in about $15$.</p>
<p>The table variant, tANS, folds the state transitions into a lookup table of size $M$ for even faster decoding, at the cost of building
the table; Zstandard's FSE is tANS. Both interleave several states in practice, so that consecutive symbols' arithmetic can run in parallel.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>encode(symbols, f, c) {                  # sum of f = M, c = cumulative f
  x <- L
  for s in reversed(symbols) {
    while x >= (L / M) * 256 * f[s]: output x mod 256; x <- x div 256
    x <- M * (x div f[s]) + x mod f[s] + c[s]
  }
  output the 4 bytes of x
}

decode(bytes, n) {
  x <- the first 4 bytes
  repeat n times {
    s <- the symbol whose slots contain x mod M
    x <- f[s] * (x div M) + x mod M - c[s]
    while x < L: x <- 256 * x + next byte
    output s
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type a text. The demo counts its characters, encodes it with rANS, decodes it back, and compares the size with the entropy of the character
counts and with a Huffman code.</p>
'''
demo_js = ESC + r'''

function anRun() {
    const txt = document.getElementById('anin').value, out = document.getElementById('anout');
    if (!txt.length || txt.length > 200000) { out.textContent = 'Type between 1 and 200,000 characters.'; return; }
    const chars = [...new Set(txt)], idx = new Map(chars.map((ch, i) => [ch, i])), xs = [...txt].map(ch => idx.get(ch));
    if (chars.length > M) { out.textContent = 'Too many different characters.'; return; }
    const counts = chars.map(() => 0); xs.forEach(i => counts[i]++);
    const model = quantise(counts), t0 = performance.now(), enc = ransEncode(xs, model), t1 = performance.now(), dec = ransDecode(enc, xs.length, model), t2 = performance.now();
    const okDec = dec.every((v, i) => v === xs[i]), n = xs.length, H = entropyBits(counts), hb = huffmanBits(counts);
    out.innerHTML = escapeHtml(n.toLocaleString('en-US') + ' characters, ' + chars.length + ' different. rANS: ' + enc.length.toLocaleString('en-US') + ' bytes, ' + (enc.length * 8 / n).toFixed(3) + ' bits per character (encoded in ' + (t1 - t0).toFixed(1) + ' ms, decoded in ' + (t2 - t1).toFixed(1) + ' ms, ' + (okDec ? 'decoded exactly' : 'decoding FAILED') + ').') + '<br/>' +
        escapeHtml('Entropy of the counts: ' + H.toFixed(3) + ' bits per character, ' + Math.ceil(H * n / 8).toLocaleString('en-US') + ' bytes; Huffman: ' + hb.toFixed(3) + ' bits per character. (The 4 bytes of the final state are included, which dominates short texts; the frequency table, which a real format would store, is not.)');
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="anin" rows="4" cols="60" oninput="anRun()">aaaaaaaaaaaaaaaabaaaaaaaaaaaaaaaaaaaacaaaaaaaaaaaaaaaaaaaaaaabaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa</textarea>
  <p id="anout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://arxiv.org/abs/0902.0271">Asymmetric Numeral Systems</a> - Duda (2009), arXiv:0902.0271.</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/1311.2540">Asymmetric Numeral Systems: Entropy Coding Combining Speed of Huffman Coding with Compression Rate of Arithmetic Coding</a> - Duda (2013), arXiv:1311.2540.</li>',
 '<li><a rel="external" href="https://doi.org/10.17487/RFC8878">RFC 8878: Zstandard Compression and the application/zstd Media Type</a> - Collet and Kucherawy (2021): FSE, a tabled ANS.</li>',
]
page('asymmetric-numeral-systems/index.html', 'Asymmetric Numeral Systems', body, 'cores/asymmetric-numeral-systems.js', demo_js, demo_html, 'anRun();', further)
