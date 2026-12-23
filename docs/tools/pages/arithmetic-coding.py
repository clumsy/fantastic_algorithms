import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A machine reports every second whether all is well. It is, $95$ times out
of $100$. You were expecting that, so the report is worth only $0.07$ bits. But
you can't send less than one bit. Or can you? You can, if you turn the whole
message into one single number.</p>
<p>This post describes arithmetic coding, which compresses a message to
within about two bits of its information content, however skewed the
probabilities are. <a href="../huffman-coding/index.html">Huffman Coding</a> gives every symbol a whole number of bits, so it cannot spend
less than one bit on a symbol that comes up $95\%$ of the time.
Arithmetic coding has no such floor: it turns the whole message into a
single number, and a symbol of probability $p$ costs $\log_2(1/p)$ bits,
fractions included.</p>
<p>The idea goes back to Peter Elias around 1960. Jorma
Rissanen and Richard Pasco made it practical with finite precision in
1976, and Ian Witten, Radford Neal and John Cleary published the integer
coder this post follows in 1987. The same coder, with better models, is
inside JPEG 2000, H.264 and H.265 video, and the LZMA compressor of 7-Zip
and xz.</p>
<p>I like it because it separates the two halves of
compression: the coder is a few lines that never change, and everything
clever is in predicting the next symbol.</p>

<h3 id="a-message-is-an-interval">A Message Is an Interval</h3>
<p>Start with the interval $[0, 1)$ and split it into one part per
symbol, each as wide as the symbol's probability. To code a symbol,
replace the interval by that symbol's part, then split the new interval
in the same proportions for the next symbol. After the whole message the
interval's width is the product of the probabilities of its symbols. Any
number inside the interval identifies the message, given its length, and
a binary fraction with $\lceil \log_2(1/\text{width}) \rceil + 1$ bits is
always enough to land inside. With $a$, $b$ and $c$ at $0.6$, $0.3$ and $0.1$,
the message $b, a, c$ ends in an interval of width $0.018$:</p>
<img src="img/intervals.svg" alt="three rows of nested intervals: [0, 1) split into a, b, c with b chosen, giving [0.6, 0.9); that split again with a chosen, giving [0.6, 0.78); that split with c chosen, giving [0.762, 0.78), width 0.018, which the 7-bit binary fraction 0.1100010 identifies" style="display: block; width: 95%; margin: 2em auto;"/>
<p>The cost of each symbol is $\log_2(1/p)$ bits, the information it
carries, so the total is the information content of the whole message
under the model, plus about two bits to finish. Averaged over a source,
that is the entropy, the bound of <a href="../entropy/index.html">Entropy and Information Lower Bounds</a>, with no rounding
per symbol and no need to code blocks of symbols together. A coin that
lands heads $95\%$ of the time has entropy $0.286$ bits per toss. On
$100{,}000$ tosses the demo's code used $0.289$ bits per toss, where
Huffman needs $1$.</p>

<h3 id="finite-precision">Finite Precision</h3>
<p>The exact interval needs more and more digits. The integer coder keeps
the bounds as $32$-bit integers $\text{low}$ and $\text{high}$, scaled so
that $[0, 2^{32})$ stands for $[0, 1)$, and narrows them with integer
arithmetic. Whenever both bounds are in the lower half, the next bit of
every number in the interval is $0$. The coder sends it and doubles the
interval, and likewise sends a $1$ when both are in the upper half.</p>
<p>The
awkward case is an interval that straddles the middle while shrinking,
say $[0.49, 0.51)$: no bit is settled yet, but the interval can get too
narrow for $32$ bits. Then the coder expands the middle half instead and
counts a <em>pending</em> bit. Once the next bit is settled, the pending
bits follow it, each inverted, since an interval just below the middle
continues $0111\ldots$ and one just above continues $1000\ldots$.</p>
<p>The decoder repeats every step. It reads the first $32$ bits as a
number, finds which symbol's part contains it, narrows its own copy of
the interval the same way, and shifts in a new bit whenever the encoder
shifted one out. Encoder and decoder must round identically, which is
why the coder uses integers and keeps the model's total count below
$2^{16}$: the products then stay below $2^{48}$ and are exact even in a
JavaScript double.</p>

<h3 id="models">Models</h3>
<p>The coder only needs, for each symbol, its share of the current
interval: a cumulative count range $[\text{cum}_s, \text{cum}_{s+1})$ out of
a total. Where that comes from is the <em>model</em>, and any model that
the decoder can reproduce works.</p>
<ul>
<li>A <em>static</em> model sends the symbol counts first, then codes
with them.</li>
<li>An <em>adaptive</em> model starts every symbol at count $1$ and adds to
a symbol's count each time it is coded. The decoder sees the same symbols
in the same order and keeps identical counts, so nothing is sent about
the statistics, and the code follows changes in the data. The price is
paid while it learns: on a short text the early symbols are coded with
poor estimates, which costs about as much as sending a table would. The counts
live in <a href="../fenwick-tree/index.html">Fenwick Trees</a>, which
Peter Fenwick designed in 1994 for exactly this: prefix sums for the
cumulative range and a descent to find the symbol for a target, both
$O(\log n)$ for $n$ symbols. Halving every count when the total nears
$2^{16}$ keeps the arithmetic exact and lets old statistics fade.</li>
<li><em>Context models</em> keep separate counts for each preceding symbol
or two, or mix many predictions. The coder does not change at all, and
better predictions turn directly into fewer bits.</li>
</ul>
<p>The demo's code round-tripped $600$ random messages under static models
of up to $21$ symbols, never more than $1.95$ bits over their information
content. It also round-tripped $200$ random byte strings with the adaptive
Fenwick-tree model, and checked that the tree's ranges and search match
a plain table.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>encode(symbol with range [cl, ch) of total) {
  r <- high - low + 1
  high <- low + floor(r * ch / total) - 1
  low  <- low + floor(r * cl / total)
  loop {
    if high < HALF: emit 0 and the pending 1s
    else if low >= HALF: emit 1 and the pending 0s; subtract HALF
    else if low >= QUARTER and high < 3 QUARTER: pending++; subtract QUARTER
    else break
    low <- 2 * low; high <- 2 * high + 1
  }
}
finish() { pending++; emit (low < QUARTER ? 0 : 1) and the pending bits }
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can compress a text with the adaptive model and decode it
again, and compare the size with the entropy of its letter counts and
with a Huffman code. You can also see how a skewed coin compresses when
Huffman cannot go below one bit per toss.</p>
'''
demo_js = ESC + r'''

function acRun() {
    const s = document.getElementById('actext').value, out = document.getElementById('acout');
    if (!s.length) { out.textContent = 'Enter some text.'; return; }
    const bytes = utf8Bytes(s), t0 = performance.now(), bits = acEncode(bytes, adaptiveModel(256)), back = utf8String(acDecode(bits, bytes.length, adaptiveModel(256))), ms = performance.now() - t0;
    const counts = new Array(256).fill(0); bytes.forEach(b => counts[b]++);
    const N = bytes.length, H = counts.reduce((a, c) => c ? a - c / N * Math.log2(c / N) : a, 0);
    const huff = huffmanBits(counts);
    const hex = []; for (let i = 0; i < Math.min(bits.length, 256); i += 4) hex.push(parseInt(bits.slice(i, i + 4).join('').padEnd(4, '0'), 2).toString(16));
    out.innerHTML = N + ' bytes → <b>' + bits.length + ' bits</b> (' + (bits.length / N).toFixed(3) + ' per byte, ' + (100 * bits.length / (8 * N)).toFixed(1) + '% of the original), decoded ' + (back === s ? 'exactly' : 'WRONGLY') + ' in ' + ms.toFixed(1) + ' ms.<br/>' +
        'For comparison: the byte entropy is ' + H.toFixed(3) + ' bits per byte, so ' + Math.ceil(H * N) + ' bits with the counts known in advance, and a Huffman code built from those counts takes ' + huff + ' bits plus its table. The adaptive model sends no table but starts with all 256 byte values equally likely, so it pays ' + Math.max(0, bits.length - Math.ceil(H * N)) + ' bits to learn the counts; that cost is fixed, so it matters less the longer the text.<br/>' +
        '<span style="font-family: monospace; font-size: 0.8em; word-break: break-all;">' + hex.join('') + (bits.length > 256 ? '…' : '') + '</span>';
}
function huffmanBits(counts) {
    let nodes = counts.filter(c => c > 0);
    if (nodes.length === 1) return nodes[0];
    let total = 0; nodes.sort((a, b) => a - b);
    while (nodes.length > 1) { const a = nodes.shift(), b = nodes.shift(), m = a + b; total += m; let i = 0; while (i < nodes.length && nodes[i] < m) i++; nodes.splice(i, 0, m); }
    return total;
}
function acCoin() {
    const p = +document.getElementById('acp').value, out = document.getElementById('accout');
    if (!(p > 0 && p < 1)) { out.textContent = 'Use 0 < p < 1.'; return; }
    const N = 20000, coin = []; for (let i = 0; i < N; i++) coin.push(Math.random() < p ? 0 : 1);
    const ones = coin.reduce((a, b) => a + b, 0), bits = acEncode(coin, adaptiveModel(2)).length, q = ones / N, H = q > 0 && q < 1 ? -(q * Math.log2(q) + (1 - q) * Math.log2(1 - q)) : 0;
    const back = acDecode(acEncode(coin, adaptiveModel(2)), N, adaptiveModel(2)).join() === coin.join();
    out.textContent = N.toLocaleString('en-US') + ' tosses, ' + ones + ' tails: ' + bits.toLocaleString('en-US') + ' bits adaptively, ' + (bits / N).toFixed(4) + ' per toss, against ' + H.toFixed(4) + ' for the entropy of this sample\'s heads and tails and Huffman\'s 1.0000; decoded ' + (back ? 'exactly' : 'WRONGLY') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="actext" rows="4" cols="60">It was the best of times, it was the worst of times, it was the age of wisdom, it was the age of foolishness, it was the epoch of belief, it was the epoch of incredulity, it was the season of Light, it was the season of Darkness.</textarea><br/>
  <button onClick="acRun()">Compress and decode</button>
  <p id="acout"></p>
  <label>heads probability <input id="acp" size="5" value="0.95"/></label>
  <button onClick="acCoin()">Code a skewed coin</button>
  <p id="accout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/214762.214771">Arithmetic Coding for Data Compression</a> - Witten, Neal and Cleary (1987), the integer coder with pending bits.</li>',
 '<li><a rel="external" href="https://doi.org/10.1147/rd.203.0198">Generalized Kraft Inequality and Arithmetic Coding</a> - Rissanen (1976), finite-precision arithmetic coding.</li>',
 '<li><a rel="external" href="https://doi.org/10.1002/spe.4380240306">A New Data Structure for Cumulative Frequency Tables</a> - Fenwick (1994), the tree, written for adaptive arithmetic coding.</li>',
]
page('arithmetic-coding/index.html', 'Arithmetic Coding', body, 'cores/arithmetic-coding.js', demo_js, demo_html, 'acRun(); acCoin();', further)
