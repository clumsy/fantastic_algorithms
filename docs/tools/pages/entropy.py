import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>I think of a number from $1$ to $1{,}000$, and you may ask questions that I answer with yes or no. Halving each time, you need ten. But suppose you know
that half of the time I choose $7$. Then you first ask "is it $7$?", and on average six questions are enough. The better you can guess, the less there is to
ask. Entropy measures how much is left.</p>
<p>It tells you how small a file can get, and when it is no use trying any longer. It tells you how good a model is that predicts the next word. And it shows that no
method can sort faster than a certain limit.</p>
<p>Claude Shannon invented it in 1948.</p>
<p>I like it because one formula measures both how far a message can be squeezed and how many questions an answer takes.</p>

<h3 id="surprise-and-entropy">Guess the Animal</h3>
<p>I think of an animal. Half of the time it is the ape, a quarter of the time the bear, and the rest is shared by the cat and the dog. How do you ask?</p>
<p>You could halve the list. "Is it the ape or the bear?" and then one more. That always takes $2$ questions. It is better to ask for the ape first, then for the bear,
and then for the cat:</p>
<table class="steps">
<thead><tr><th></th><th>how often</th><th>questions</th><th>together</th></tr></thead>
<tbody>
<tr><td>ape</td><td>1/2</td><td>1</td><td>0.5</td></tr>
<tr><td>bear</td><td>1/4</td><td>2</td><td>0.5</td></tr>
<tr><td>cat</td><td>1/8</td><td>3</td><td>0.375</td></tr>
<tr><td>dog</td><td>1/8</td><td>3</td><td>0.375</td></tr>
<tr><td></td><td></td><td></td><td class="result">1.75</td></tr>
</tbody>
</table>
<p>That is $1.75$ questions on average, and there is no better way.</p>
<p><b>Look at the numbers of questions.</b> $\frac{1}{2}$ is one halving, $\frac{1}{4}$ is two and $\frac{1}{8}$ is three. So something that happens with the
probability $p$ takes $\log_2(1/p)$ questions. The rarer it is, the more it surprises you. The average of this is the entropy,
$$H = \sum_i p_i \log_2 \frac{1}{p_i}.$$
Each question is one bit.</p>
<p>If all four animals were equally likely, it would be $2$. If I always thought of the ape, it would be $0$. You wouldn't have to ask.</p>

<h3 id="codes-and-the-kraft-inequality">From Questions to Files</h3>
<p>Write down the answers, $0$ for yes and $1$ for no. The ape is $0$, the bear is $10$, the cat $110$ and the dog $111$. Now you can store a long list of
animals with $1.75$ bits for each and not with $2$. Nothing is needed between them, because no code is the beginning of another one.</p>
<p><b>There is only so much room.</b> The $0$ takes half of all the possible beginnings, the $10$ takes a quarter, and the last two take an eighth each. Then
everything is taken. If you want a shorter code for one animal, another one gets a longer code. This is Kraft's inequality, $\sum_i 2^{-\ell_i} \le 1$ for the
lengths $\ell_i$.</p>
<p><b>That is why nobody can beat the entropy.</b> The best you can do is to give each one as much room as it comes up. <a
href="../huffman-coding/index.html">Huffman Coding</a> finds the best code with whole bits.</p>
<h3 id="whole-bits">Whole Bits Are Wasteful</h3>
<p>A coin shows heads in $90\%$ of the cases. Its entropy is $0.47$ bits, but you can't write down less than one bit for a toss. So take several
tosses together and give a code to the whole group:</p>
<img src="img/entropy.svg" alt="left: the entropy of a coin as a function of its heads probability p, an arch from 0 at p = 0 to 1 bit at p = 0.5 and back to 0, with p = 0.9 marked at 0.469 bits. Right: bits per toss of a Huffman code on blocks of 1 to 8 tosses of the 0.9 coin, 1.00, 0.65, 0.53, 0.49, 0.48, 0.47, 0.47, 0.48, approaching the entropy line at 0.469" style="display: block; width: 95%; margin: 2em auto;"/>
<p>With four tosses together it is already $0.49$. <a href="../arithmetic-coding/index.html">Arithmetic Coding</a> gets there without groups.</p>

<h3 id="cross-entropy-and-kl-divergence">If You Guess Wrong</h3>
<p>You don't know that I like the ape. You think all four are equally likely, and you halve the list. You need $2$ questions and not $1.75$. The $0.25$ is the price of a
wrong belief:</p>
<img src="img/ledger.svg" alt="a ledger for four symbols a, b, c, d with probabilities 1/2, 1/4, 1/8, 1/8: their own code spends 1, 2, 3, 3 bits, a plain 2-bit code spends 2 each, so the extra per symbol is +1, 0, -1, -1 bits, which averages to +0.25 when weighted by the probabilities. A stacked bar shows the 2 bits paid as 1.75 bits of entropy needed plus 0.25 bits of KL divergence extra" style="display: block; width: 95%; margin: 2em auto;"/>
<p>For the cat and the dog you are even faster. But they come up so rarely that it doesn't help you.</p>
<p><b>These three numbers have names.</b> What you pay is the cross-entropy, what you need is the entropy, and the difference is the Kullback-Leibler divergence. If $p$ is how it
really is and $q$ is what you believe, then
$$\underbrace{\sum_i p_i \log_2 \frac{1}{q_i}}_{\text{paid}} = \underbrace{H(p)}_{\text{needed}} + \underbrace{D(p \,\|\, q)}_{\text{extra}}.$$
The extra is never less than $0$. It is $0$ only if you believe the truth.</p>
<p><b>One mistake is worse than the other.</b> You think a coin shows heads in $90\%$ of the cases, but it is fair. Then you pay $0.74$ bits too much for each toss. The other way
round it is $0.53$. Believing that something common is rare is the expensive mistake.</p>
<p><b>Never say never.</b> If you give something the probability $0$ and it happens, you have no code for it, and the price is infinite. So give everything a little.
Programs that learn from a text start with one for every letter.</p>

<h3 id="how-good-is-a-model">How Good Is a Model?</h3>
<p>A language model says how likely each next word is. How do you give it a mark? Look at the word that really came, and at the probability that it had. If that was
$\frac{1}{8}$, the word costs $3$ bits. The average over a long text is the cross-entropy. This is the "loss" that goes down during training.</p>
<p>What you see is needed and extra together. The entropy of the language itself is in it, and nobody knows it exactly. So a loss of $0$ is impossible.</p>
<p><b>Which model do you choose?</b> The one that makes the data that you have as short as possible. This is the same as choosing the one under which the data is most likely.
Statisticians call it maximum likelihood.</p>

<h3 id="counting-bounds">No Faster Than This</h3>
<p>Questions also have a limit when all the answers are equally likely. With three questions you can tell $8$ things apart, with ten $1{,}024$, and with $n$ of them $2^n$.</p>
<p><b>That limits sorting.</b> Whoever sorts by comparing asks one question after another. $1{,}000$ items can be in $1{,}000!$ different orders, and a method has to
tell them all apart. That takes at least $\log_2(1{,}000!) \approx 8{,}530$ comparisons. Merge sort needs at most $8{,}977$. So there is hardly anything left to win. In
general it takes about $n \log_2 n$.</p>
<p><b>To be faster you must not compare.</b> If you sort numbers by their digits, you ask questions with ten answers.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Letters aren't dice.</b> If you only count letters, English needs a little more than $4$ bits for each. But after a "q" there is nearly always a "u". A good program sees such
patterns, and gets by with half of that or less. The entropy depends on how much you know.</p>
<p><b>Random data can't be squeezed.</b> A photo in JPEG, a zip file and everything encrypted look random already. So compress first and encrypt afterwards, never the other
way round.</p>
<p><b>Bits or nats?</b> Programs for machine learning use the natural logarithm. Divide their numbers by $0.69$ to get bits.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># bits for something that comes up with probability p
surprise(p) = log2(1 / p)

# what you need, on average
entropy(p) = sum of p_i * log2(1 / p_i)

# what you pay if you believe q
cross_entropy(p, q) = sum of p_i * log2(1 / q_i)

# the price of believing q
extra(p, q) = cross_entropy(p, q) - entropy(p)

# are there codes with these lengths?
possible(lengths) = (sum of 2^(-l_i) &lt;= 1)

# comparisons to sort n items, at least
sorting(n) = log2(n!)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Measure a text of your own, letter by letter. Then store a second text with a code that was made for the first one, and see what the wrong
belief costs. At the end you can put the tosses of a coin into groups.</p>
'''
demo_js = ESC + r'''

function enText() {
    const s = document.getElementById('ent').value, out = document.getElementById('enout');
    if (!s.length) { out.textContent = 'Enter some text.'; return; }
    const { H, counts } = entropyOfText(s), syms = [...counts.keys()], p = normalise(syms.map(c => counts.get(c)));
    const hl = huffmanLengths(p), sl = shannonLengths(p), Lh = averageLength(p, hl), Ls = averageLength(p, sl), N = [...s].length;
    const order = syms.map((c, i) => i).sort((a, b) => p[b] - p[a]).slice(0, 12);
    const show = c => c === ' ' ? 'space' : c === '\n' ? 'newline' : c;
    out.innerHTML = N + ' characters, ' + syms.length + ' different ones. The entropy is <b>' + H.toFixed(3) + '</b> bits for each. So the text needs at least ' + Math.ceil(H * N) + ' bits if you code letter by letter, and now it takes ' + 8 * new TextEncoder().encode(s).length + '.<br/>Huffman coding needs ' + Lh.toFixed(3) + ' bits for each.<br/>' +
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
  <button onClick="enMismatch()">Store it with the first text's code</button>
  <p id="enmout"></p>
  <label>chance of heads <input id="enp" size="5" value="0.9"/></label>
  <button onClick="enCoin()">Put tosses together</button>
  <p id="encout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1002/j.1538-7305.1948.tb01338.x">A Mathematical Theory of Communication</a> - Shannon (1948), entropy and the source coding theorem.</li>',
 '<li>A Device for Quantizing, Grouping, and Coding Amplitude-Modulated Pulses - Kraft (1949), MIT master\'s thesis, the inequality.</li>',
 '<li><a rel="external" href="https://doi.org/10.1214/aoms/1177729694">On Information and Sufficiency</a> - Kullback and Leibler (1951), the divergence.</li>',
 '<li>Elements of Information Theory - Cover and Thomas (second edition 2006), chapters 2, 5 and 11, entropy, codes, and large deviations.</li>',
]
page('entropy/index.html', 'Entropy and Information Lower Bounds', body, 'cores/entropy.js', demo_js, demo_html, 'enText(); enMismatch(); enCoin();', further)
