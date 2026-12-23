import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>I think of a number from $1$ to $1{,}000$, and you may ask questions that
I answer with yes or no. Halving each time, you need ten. But suppose you know
that half of the time I choose $7$. Then you first ask "is it $7$?", and on
average six questions are enough. The better you can guess, the less there is
to ask. Entropy measures how much is left.</p>
<p>This post describes entropy, the number of bits that information
really needs, and the lower bounds it gives for compression, random
generation and searching. A source that emits symbol $i$ with probability
$p_i$ has entropy $H = \sum_i p_i \log_2 (1/p_i)$ bits per symbol, and no
lossless code can average fewer.</p>
<p>Claude Shannon proved this in 1948 in
the paper that started information theory. The same counting shows that
sorting $n$ items needs about $n \log_2 n$ comparisons.</p>
<p>Several posts on
this site measure themselves against it: <a href="../huffman-coding/index.html">Huffman Coding</a> comes within one bit per symbol of the entropy, and Knuth and Yao, in <a href="../knuth-yao/index.html">Exact Sampling from Random Bits (Knuth-Yao)</a>, showed that turning
fair coin flips into any distribution needs between $H$ and $H + 2$ flips
on average.</p>
<p>Its two relatives measure what a code or a model built for the wrong
probabilities costs: cross-entropy, the average total bits you pay, and
the Kullback-Leibler divergence, the average extra bits over the
entropy.</p>
<p>I like it because one formula measures both how
much a message can be squeezed and how many questions an answer takes.</p>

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
overlap. The codewords $0$, $10$, $110$ and $111$ take a half, a quarter and
two eighths, and nothing is left for a fifth.</p>
<p>Minimising the average length $\sum p_i \ell_i$ under that
constraint gives $\ell_i = \log_2(1/p_i)$ and an average of exactly $H$: for
any lengths with $\sum_i 2^{-\ell_i} = 1$, the difference
$\sum p_i \ell_i - H = \sum p_i \log_2 \frac{p_i}{2^{-\ell_i}}$ is a
Kullback-Leibler divergence, which Gibbs' inequality below shows is never
negative.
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

<h3 id="cross-entropy-and-kl-divergence">Cross-Entropy and KL Divergence</h3>
<p>Every code is a bet on the probabilities. A codeword of length
$\ell_i$ is the right length for a symbol of probability
$q_i = 2^{-\ell_i}$, so using a code means believing some distribution
$q$, and each occurrence of symbol $i$ costs $\log_2(1/q_i)$ bits. If the
symbols really come with probabilities $p$, three numbers describe the
bill, all averages in bits per symbol:</p>
<ul>
<li><em>Entropy</em> $H(p) = \sum_i p_i \log_2(1/p_i)$: what you
<em>need</em> to pay, the average with the right code.</li>
<li><em>Cross-entropy</em> $H(p, q) = \sum_i p_i \log_2(1/q_i)$: what
you <em>actually pay</em>, the average total with the code you have. Each
symbol is charged at the code's price $\log_2(1/q_i)$, and the charges
are averaged by how often the symbol really occurs, $p_i$.</li>
<li><em>KL divergence</em>
$D(p \,\|\, q) = \sum_i p_i \log_2(p_i / q_i)$: the average
<em>extra</em> per symbol, the waste. Solomon Kullback and Richard
Leibler introduced it in 1951.</li>
</ul>
<p>They are one ledger: paid $=$ needed $+$ extra, or
$$H(p, q) = H(p) + D(p \,\|\, q),$$
since $\log_2(1/q_i) = \log_2(1/p_i) + \log_2(p_i/q_i)$ for every symbol.
Cross-entropy is a total and KL is a difference. A message of $N$ symbols
coded with $q$'s code takes about $N \cdot H(p, q)$ bits, of which
$N \cdot H(p)$ were unavoidable and $N \cdot D(p \,\|\, q)$ were thrown
away by believing the wrong probabilities.</p>
<p>Take four symbols with probabilities $1/2$, $1/4$, $1/8$ and $1/8$.
Their own code, $0$, $10$, $110$ and $111$, averages $H(p) = 1.75$ bits. A
plain two-bit code is the right code for $q = $ a quarter each, and on
this source it averages $H(p, q) = 2$ bits. So $D = 0.25$ bits per symbol
are wasted:</p>
<img src="img/ledger.svg" alt="a ledger for four symbols a, b, c, d with probabilities 1/2, 1/4, 1/8, 1/8: their own code spends 1, 2, 3, 3 bits, a plain 2-bit code spends 2 each, so the extra per symbol is +1, 0, -1, -1 bits, which averages to +0.25 when weighted by the probabilities. A stacked bar shows the 2 bits paid as 1.75 bits of entropy needed plus 0.25 bits of KL divergence extra" style="display: block; width: 95%; margin: 2em auto;"/>
<p>The per-symbol extra $\log_2(p_i/q_i)$ can be negative. The two-bit code
is one bit <em>cheaper</em> than the right code for $c$ and $d$, because it
treats them as more likely than they are. But the code lengths share a
fixed budget: by the Kraft inequality the $q_i$ sum to at most $1$, so
making some codewords shorter forces others to be longer. A wrong code
always ends up overcharging the common symbols to undercharge the rare
ones, and, weighted by how often each one occurs, that never pays off. Here
$a$, half of all symbols, costs one bit more, while $c$ and $d$, a quarter
together, each save one bit: $+1/2 - 1/8 - 1/8 = +0.25$.</p>
<ul>
<li><em>KL is never negative</em>, and zero only when $q = p$. This is
<em>Gibbs' inequality</em>. Since $\ln x \le x - 1$,
$-D(p \,\|\, q) \ln 2 = \sum p_i \ln(q_i/p_i) \le \sum (q_i - p_i) \le 0$.
It is the precise form of "no code beats the entropy": cross-entropy is
at least entropy, with equality only for the right code.</li>
<li><em>It is not symmetric</em>, because the averaging uses the true
probabilities $p$, not the believed ones. Coding a fair coin with a code
built for a coin that lands heads $90\%$ of the time pays $0.15$ bits for
heads but $3.32$ for tails, half the time: $1.74$ bits per toss, $0.74$
more than needed. Coding the $0.9$ coin with a fair coin's one bit per
toss pays $1$ bit against $0.47$ needed: $0.53$ extra. Believing that
something is rare when it is common is the expensive mistake.</li>
<li><em>A zero is fatal.</em> If $q_i = 0$ for a symbol that does occur,
its price $\log_2(1/q_i)$ is infinite: the code has no codeword for it.
That is why a code built from a sample of text gives every symbol some
count, with add-one smoothing or an escape code, before
<a href="../huffman-coding/index.html">Huffman Coding</a> text it has not
seen.</li>
<li><em>Cross-entropy is the loss function of machine learning.</em> A
model that predicts probabilities $q$ is scored by the average of
$\log_2(1/q_i)$ over the true outcomes, the log loss, which is the
cross-entropy of the data under the model: the bits it would take to
compress the data with the model's predictions. The data's own entropy
does not depend on the model, so lowering the loss lowers exactly the KL
part, the extra bits. This is also what <em>maximum likelihood</em> does.
The likelihood of $N$ observations under the model is $\prod_j q_{x_j}$,
and its negative logarithm in base $2$ is exactly the number of bits that
$q$'s code spends on them: $N \cdot H(\hat p, q)$, with $\hat p$ the
observed frequencies. Maximising the likelihood is therefore minimising
the cross-entropy, which is minimising $D(\hat p \,\|\, q)$: choosing the
model whose code would compress the data best. For a single categorical
distribution the best choice is $q = \hat p$, the observed frequencies,
where the extra bits are zero. Machine learning usually takes natural logarithms, so the
units are nats rather than bits. The <em>perplexity</em>, $2^{H(p, q)}$
with $H$ in bits or $e^{H(p, q)}$ in nats, is the number of equally
likely choices the model is effectively guessing among.</li>
<li><em>KL sets the tails of sums.</em> The probability that $n$ tosses of
a $p$-coin show heads at least $an$ times, for $a &gt; p$, is
$e^{-n D(a \| p) + o(n)}$ with $D$ in nats. The likeliest way for the $p$-coin to show
that many heads is to look like an $a$-coin for the whole run, and each
toss of that disguise costs a factor $e^{-D(a \| p)}$ in probability. This is
the exact exponent that <a href="../tail-bounds/index.html">Tail Bounds and Amplification</a> approximates. For $1{,}000$ tosses at $p = 0.1$,
$e^{-nD(0.2 \| 0.1)}$ bounds twice the mean by $5.2 \times 10^{-20}$,
against a true $2.9 \times 10^{-21}$ and $3.3 \times 10^{-15}$ from the
simpler form.</li>
</ul>
<p>Which one to quote depends on the question. For the size of a file or a
model's loss, the total cost, use cross-entropy. For how far a model is
from the truth, the avoidable part, use KL. They differ by $H(p)$, which
is fixed by the data.</p>
<p>In the demo below, coding the pangram "pack my box with five dozen
liquor jugs" with a Huffman code built from the smoothed letter counts
of the demo's first text, the one about the fox, costs $4.62$ bits per character. Its own
optimal code would cost $4.49$. The cross-entropy is $4.59$: $4.44$ bits
of entropy needed plus $D = 0.15$ bits extra for the borrowed
statistics.</p>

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
filters and <a href="../perfect-hashing/index.html">Minimal Perfect Hashing</a>, which throw the keys away and keep only a few bits per key,
can be so much smaller than a hash table. Of the $n^n$ functions from $n$
keys to $n$ slots, $n!$ are one-to-one, so naming a minimal perfect hash
function takes at least $\log_2(n^n / n!) \approx n \log_2 e$ bits,
$1.44$ bits per key, which is the bound practical constructions aim
for.</p>
<p>The demo's code checked $H \le$ Huffman $\le$ Shannon $&lt; H + 1$ and
the Kraft inequality on $500$ random sources. For the $0.9$ coin,
Huffman on blocks of $1$, $4$ and $8$ tosses used $1.000$, $0.493$ and
$0.476$ bits per toss.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>entropy(p) = sum over i of p_i * log2(1 / p_i)          # bits per symbol
kraft(lengths) = sum over i of 2^(-l_i)               # <= 1 iff a prefix code exists
shannon_lengths(p) = ceil(log2(1 / p_i)) for each i  # H <= average < H + 1
comparison_lower_bound(n) = ceil(log2(n!))           # ~ n log2 n - 1.44 n
cross_entropy(p, q) = sum of p_i * log2(1 / q_i)       # a code built for q, used on p
kl(p, q) = cross_entropy(p, q) - entropy(p)          # >= 0, zero only if q = p
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter a text and see its entropy per character, the
Huffman and Shannon code lengths it allows, and how many bits the whole
text needs at the entropy. You can code a second text with the first
text's statistics and see the cost of the mismatch, and see how coding
blocks of tosses brings a biased coin close to its entropy.</p>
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
function enMismatch() {
    const a = document.getElementById('ent').value, b = document.getElementById('ent2').value, out = document.getElementById('enmout');
    if (!a.length || !b.length) { out.textContent = 'Enter both texts.'; return; }
    const m = mismatch(a, b);
    out.innerHTML = 'Second text: entropy ' + m.H.toFixed(3) + ' bits per character, its own Huffman code ' + m.ownBits.toFixed(3) + '.<br/>With the first text\'s letter counts, add-one smoothed over ' + m.syms.length + ' symbols: cross-entropy ' + m.crossH.toFixed(3) + ', so <b>D = ' + m.kl.toFixed(3) + '</b> bits per character wasted; a Huffman code built from those counts costs ' + m.borrowedBits.toFixed(3) + '.' +
        (m.p.some((x, i) => x > 0 && normalise(jointCounts(a, b).pa)[i] === 0) ? ' Some of its characters never occur in the first text: without smoothing the cross-entropy would be infinite.' : '');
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
  <textarea id="ent2" rows="2" cols="60">pack my box with five dozen liquor jugs</textarea><br/>
  <button onClick="enMismatch()">Code it with the first text's statistics</button>
  <p id="enmout"></p>
  <label>heads probability <input id="enp" size="5" value="0.9"/></label>
  <button onClick="enCoin()">Code blocks of tosses</button>
  <p id="encout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1002/j.1538-7305.1948.tb01338.x">A Mathematical Theory of Communication</a> - Shannon (1948), entropy and the source coding theorem.</li>',
 '<li>A Device for Quantizing, Grouping, and Coding Amplitude-Modulated Pulses - Kraft (1949), MIT master\'s thesis, the inequality.</li>',
 '<li><a rel="external" href="https://doi.org/10.1214/aoms/1177729694">On Information and Sufficiency</a> - Kullback and Leibler (1951), the divergence.</li>',
 '<li>Elements of Information Theory - Cover and Thomas (second edition 2006), chapters 2, 5 and 11, entropy, codes, and large deviations.</li>',
]
page('entropy/index.html', 'Entropy and Information Lower Bounds', body, 'cores/entropy.js', demo_js, demo_html, 'enText(); enMismatch(); enCoin();', further)
