import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>This post describes entropy, the number of bits that information
really needs, and the lower bounds it gives for compression, random
generation and searching. A source that emits symbol $i$ with probability
$p_i$ has entropy $H = \sum_i p_i \log_2 (1/p_i)$ bits per symbol, and no
lossless code can average fewer. Claude Shannon proved this in 1948 in
the paper that started information theory. The same counting shows that
sorting $n$ items needs about $n \log_2 n$ comparisons. Several posts on
this site measure themselves against it: <a href="../huffman-coding/index.html">Huffman
coding</a> comes within one bit per symbol of the entropy, and
<a href="../knuth-yao/index.html">Knuth and Yao</a> showed that turning
fair coin flips into any distribution needs between $H$ and $H + 2$ flips
on average. I like it because one formula measures both how much a
message can be squeezed and how many questions an answer takes.</p>

<h3 id="surprise-and-entropy">Surprise and Entropy</h3>
<p>An event of probability $p$ carries $\log_2(1/p)$ bits of
information: a fair coin toss carries $1$ bit, a roll of a fair
eight-sided die $3$, and a certain event $0$. Entropy is the expected
information per symbol. It is largest, $\log_2 k$, when all $k$ symbols
are equally likely, and smaller the more predictable the source is. A
coin that lands heads $90\%$ of the time has only $0.469$ bits of entropy
per toss, so a long run of such tosses can in principle be stored in
under half a bit each:</p>
<img src="img/entropy.svg" alt="left: the entropy of a coin as a function of its heads probability p, an arch from 0 at p = 0 to 1 bit at p = 0.5 and back to 0, with p = 0.9 marked at 0.469 bits. Right: bits per toss of a Huffman code on blocks of 1 to 8 tosses of the 0.9 coin, 1.00, 0.65, 0.53, 0.49, 0.48, 0.47, 0.47, 0.48, approaching the entropy line at 0.469" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="codes-and-the-kraft-inequality">Codes and the Kraft Inequality</h3>
<p>A prefix code gives each symbol a codeword such that none is the start
of another, so a stream decodes without separators. Codeword lengths
$\ell_i$ are possible exactly when $\sum_i 2^{-\ell_i} \le 1$, the
<em>Kraft inequality</em>. Each codeword of length $\ell$ uses up a
$2^{-\ell}$ share of all infinite bit strings, and the shares cannot
overlap. Minimising the average length $\sum p_i \ell_i$ under that
constraint gives $\ell_i = \log_2(1/p_i)$ and an average of exactly $H$.
That is the lower bound. Rounding the lengths up to whole numbers,
$\lceil \log_2(1/p_i) \rceil$, still satisfies Kraft and costs less than
one extra bit, so the best code lies between $H$ and $H + 1$.</p>
<p>The extra bit matters for skewed sources. A single toss of the $0.9$ coin
cannot use less than one bit, more than twice its entropy. Coding blocks of $k$
tosses together spreads the extra bit over $k$ symbols: Huffman on
blocks of $4$ tosses already uses $0.49$ bits per toss. The cost does
not fall at every step, because the rounding loss varies with $k$.
Arithmetic coding gets the same effect without building a code for every
block.</p>

<h3 id="counting-bounds">Counting Bounds</h3>
<p>The same argument bounds algorithms that decide by yes-or-no questions.
To tell apart $N$ possible answers, a decision tree needs $N$ leaves, so
some path has at least $\log_2 N$ questions. A comparison sort must tell
apart all $n!$ orders, so it needs $\log_2(n!) \approx n \log_2 n - 1.44n$
comparisons in the worst case. For $1{,}000$ items that is $8{,}530$, and
merge sort's worst case is $8{,}977$, within about $5\%$. Binary search
needs $\lceil \log_2(n + 1) \rceil$ probes for $n + 1$ possible answers, and
that is what it uses. A structure that stores a set of $n$ keys out of a
universe of $U$ needs at least $\log_2 \binom{U}{n}$ bits. That is why
filters and <a href="../perfect-hashing/index.html">minimal perfect hash
functions</a>, which throw the keys away and keep only a few bits per key,
can be so much smaller than a hash table.</p>
<p>The demo's code checked $H \le$ Huffman $\le$ Shannon $&lt; H + 1$ and
the Kraft inequality on $500$ random sources. For the $0.9$ coin,
Huffman on blocks of $1$, $4$ and $8$ tosses used $1.000$, $0.493$ and
$0.476$ bits per toss.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>entropy(p) = sum over i of p_i log2(1 / p_i)          // bits per symbol
kraft(lengths) = sum over i of 2^(-l_i)               // <= 1 iff a prefix code exists
shannon_lengths(p) = ceil(log2(1 / p_i)) for each i  // H <= average < H + 1
comparison_lower_bound(n) = ceil(log2(n!))           // ~ n log2 n - 1.44 n
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter a text and see its entropy per character, the
Huffman and Shannon code lengths it allows, and how many bits the whole
text needs at the entropy. You can also see how coding blocks of tosses
brings a biased coin close to its entropy.</p>
'''
demo_js = ESC + r'''

function enText() {
    const s = document.getElementById('ent').value, out = document.getElementById('enout');
    if (!s.length) { out.textContent = 'Enter some text.'; return; }
    const { H, counts } = entropyOfText(s), syms = [...counts.keys()], p = normalise(syms.map(c => counts.get(c)));
    const hl = huffmanLengths(p), sl = shannonLengths(p), Lh = averageLength(p, hl), Ls = averageLength(p, sl), N = [...s].length;
    const order = syms.map((c, i) => i).sort((a, b) => p[b] - p[a]).slice(0, 12);
    const show = c => c === ' ' ? 'space' : c === '\n' ? 'newline' : c;
    out.innerHTML = N + ' characters, ' + syms.length + ' distinct: entropy <b>' + H.toFixed(3) + '</b> bits per character, so at least ' + Math.ceil(H * N) + ' bits for the text with any symbol-by-symbol code, against ' + 8 * new TextEncoder().encode(s).length + ' as UTF-8.<br/>Huffman averages ' + Lh.toFixed(3) + ' bits, Shannon\'s rounded lengths ' + Ls.toFixed(3) + ' (Kraft sums ' + kraftSum(hl).toFixed(3) + ' and ' + kraftSum(sl).toFixed(3) + ').<br/>' +
        order.map(i => escapeHtml(show(syms[i])) + ': p ' + p[i].toFixed(3) + ', ' + hl[i] + ' bits').join('; ') + (syms.length > 12 ? '; and ' + (syms.length - 12) + ' more' : '') + '.';
}
function enCoin() {
    const q = +document.getElementById('enp').value, out = document.getElementById('encout');
    if (!(q > 0 && q < 1)) { out.textContent = 'Use 0 < p < 1.'; return; }
    const rows = []; for (let k = 1; k <= 10; k++) rows.push(k + ': ' + blockHuffman([q, 1 - q], k).toFixed(3));
    out.textContent = 'Entropy ' + entropy([q, 1 - q]).toFixed(3) + ' bits per toss. Huffman bits per toss for blocks of k tosses — ' + rows.join(', ') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="ent" rows="3" cols="60">the quick brown fox jumps over the lazy dog and then the dog sleeps while the fox runs away into the woods</textarea><br/>
  <button onClick="enText()">Measure</button>
  <p id="enout"></p>
  <label>heads probability <input id="enp" size="5" value="0.9"/></label>
  <button onClick="enCoin()">Code blocks of tosses</button>
  <p id="encout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1002/j.1538-7305.1948.tb01338.x">A Mathematical Theory of Communication</a> - Shannon (1948), entropy and the source coding theorem.</li>',
 '<li>A Device for Quantizing, Grouping, and Coding Amplitude-Modulated Pulses - Kraft (1949), MIT master\'s thesis, the inequality.</li>',
 '<li>Elements of Information Theory - Cover and Thomas (second edition 2006), chapters 2 and 5.</li>',
]
page('entropy/index.html', 'Entropy and Information Lower Bounds', body, 'cores/entropy.js', demo_js, demo_html, 'enText(); enCoin();', further)
