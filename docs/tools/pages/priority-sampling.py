import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A million invoices come in, and there is room for only a thousand. Tomorrow somebody will ask how much was spent on travelling. Or on paper, or in March. Which question it will be nobody knows yet. Which thousand invoices do you keep?</p>
<p>If you pick them at random, the largest ones are probably missing. A single one over a million counts for more than ten thousand small ones. If you keep only the largest, you know nothing about all the small ones, and together they may be a lot.</p>
<p>So the large ones should nearly always stay, and of the small ones a few, <b>which then stand for the others</b>. The question is how much each of them has to count, so that the sum is right on average.</p>
<p>That is what happens in large networks. Millions of connections run through a device, and it can remember only a few. Still, in the evening you want to know who has used how much.</p>
<p>I like it because a single number does the whole calculation in the end.</p>

<h3 id="priorities">Six Invoices, and Three May Stay</h3>
<p>The invoices are over 90, 40, 10, 8, 6 and 6 euros. Together that is 160. For each of them draw a number between 0 and 1 at random, and <b>divide the amount by it</b>. Whoever gets the most points stays:</p>
<table class="steps">
<thead><tr><th>invoice</th><th>A</th><th>B</th><th>C</th><th>D</th><th>E</th><th>F</th></tr></thead>
<tbody>
<tr><td>amount</td><td>90</td><td>40</td><td>10</td><td>8</td><td>6</td><td>6</td></tr>
<tr><td>drawn</td><td>0.6</td><td>0.5</td><td>0.8</td><td>0.2</td><td>0.3</td><td>0.9</td></tr>
<tr><td>points</td><td class="result">150</td><td class="result">80</td><td>12.5</td><td class="result">40</td><td>20</td><td>6.7</td></tr>
</tbody>
</table>
<p>A, B and D stay. A large amount gets many points almost whatever number it draws. A small one needs luck, and this time D was lucky.</p>
<p>Now remember one more number, the points of the first one that didn't make it. That is E with 20. <b>That is the bar.</b> Whoever is larger than the bar counts as it is. Whoever is smaller counts as much as the bar:</p>
<table class="steps">
<thead><tr><th>stays</th><th>amount</th><th>counts as</th></tr></thead>
<tbody>
<tr><td>A</td><td>90</td><td>90</td></tr>
<tr><td>B</td><td>40</td><td>40</td></tr>
<tr><td>D</td><td>8</td><td class="result">20</td></tr>
<tr><td>together</td><td></td><td>150</td></tr>
</tbody>
</table>
<p>In truth it was 160. D was only over 8, but it stands for C, E and F too, which were thrown away.</p>
<img src="img/priorities.svg" alt="six columns with the points of the invoices and a dashed orange line at 20; A, B and D are above it and blue, the others are grey"/>

<h3 id="asking">Now the Question Comes</h3>
<p>Somebody asks how much was spent on travelling. Look through the invoices that you have kept, take those for travelling, and add up what they count. That's all. You needn't have known the question when you threw the others away.</p>
<p>Whether it is about a day, a town or a person, the answer is right on average. The more is spent on it, the more exact it is.</p>

<h3 id="why-it-is-unbiased">Why Is It Right on Average?</h3>
<p>Say the bar is at 20, and an invoice is over 5 euros. For it to get past the bar, $5$ divided by the number drawn has to be more than $20$. So it must draw less than $\frac14$, and that happens in one case out of four. Then it counts as 20.</p>
<p>In one of four cases 20, and otherwise nothing. On average that is</p>
<p>$$\tfrac14 \cdot 20 = 5,$$</p>
<p>and that is exactly its amount. An invoice over 30 always gets past the bar and counts as 30. So that is right too. It holds for each of them, whatever the bar is, and so it also holds for every sum.</p>
<p>How much does it help? In the demo there are ten thousand invoices, and a hundred may stay. If you choose them so, you are usually off by about a sixth. If you simply pick a hundred at random, you can be off by more than the whole sum.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you want to ask later:</p>
<ul>
<li><b>Sums over parts that you don't know yet.</b> Take this.</li>
<li><b>You know the question already.</b> Then simply add up while the invoices come in.</li>
<li><b>Only how many there are, not how much.</b> Then each counts the same, and a <a href="../reservoir-sampling/index.html">fair sample</a> is enough.</li>
<li><b>You want to draw some by their weight, but not add up anything.</b> See <a href="../weighted-reservoir/index.html">a lottery with tickets</a>. It works in nearly the same way.</li>
<li><b>Only the largest ones matter.</b> Then keep a <a href="../space-saving/index.html">notebook with a few lines</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Keep one more than you need.</b> You need the points of the first one that didn't make it. In a stream, always keep one more and throw out the last of them.</p>
<p><b>Draw anew for each invoice.</b> If the number depends on the amount, everything gets skewed.</p>
<p><b>Never draw exactly 0.</b> You can't divide by that.</p>
<p><b>On average doesn't mean always.</b> For a very small part perhaps none of its invoices is left, and the answer is 0. You can't expect more from a hundred of ten thousand.</p>
<p>Nick Duffield, Carsten Lund and Mikkel Thorup invented it for the network of a telephone company. Mario Szegedy proved in 2006 that hardly anything better is possible.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>keep(invoices, k) {
  for each invoice {
    u <- a random number, more than 0, up to 1
    points <- its amount / u
    remember it, but only the k + 1 with most points
  }
  bar <- the lowest points of these k + 1
  throw that one away
}

how_much(which ones) {
  sum <- 0
  for each kept invoice that belongs to them
    sum <- sum + max(its amount, bar)
  return sum
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>There are ten thousand invoices, many small ones and a few huge ones. The question is how much every seventh of them is over together. Two hundred times a few are kept, once with points and once simply at random. How far off are the answers? Then keep more of them.</p>
'''
demo_js = ESC + r'''

let psItems = null;
function psData() {
    psItems = Array.from({ length: 10000 }, (_, i) => ({ key: i, w: Math.floor(1 / Math.pow(1 - Math.random(), 1 / 1.2)) }));
    psRun();
}
function psRun() {
    if (!psItems) return psData();
    const k = parseInt(document.getElementById('psk').value, 10), n = psItems.length, pred = key => key % 7 === 0;
    const truth = psItems.filter(it => pred(it.key)).reduce((s, it) => s + it.w, 0), total = psItems.reduce((s, it) => s + it.w, 0);
    const runs = 200, ep = [], eu = [];
    let shown = null, firstUniform = 0;
    for (let r = 0; r < runs; r++) {
        const res = prioritySampleStream(psItems, k); ep.push(subsetEstimate(res, pred) / truth - 1);
        if (!r) shown = res;
        const idx = new Set(); while (idx.size < k) idx.add(Math.floor(Math.random() * n));
        let s = 0; for (const i of idx) if (pred(i)) s += psItems[i].w; eu.push(s * n / k / truth - 1);
        if (!r) firstUniform = s * n / k;
    }
    const rms = a => Math.sqrt(a.reduce((s, x) => s + x * x, 0) / a.length), mean = a => a.reduce((s, x) => s + x, 0) / a.length;
    const heavy = psItems.slice().sort((a, b) => b.w - a.w).slice(0, 5).map(it => it.w.toLocaleString()).join(', ');
    document.getElementById('psout').innerHTML = '<p>All together are over ' + total.toLocaleString() + ' euros, and the five largest over ' + heavy + '. Every seventh together makes ' + truth.toLocaleString() + '.</p>' +
        '<table class="trace"><tr><th></th><th>first answer</th><th>wrong on average by</th><th>usually off by</th></tr>' +
        '<tr><td>with points</td><td>' + Math.round(subsetEstimate(shown, pred)).toLocaleString() + '</td><td>' + (100 * mean(ep)).toFixed(1) + '%</td><td><b>' + (100 * rms(ep)).toFixed(1) + '%</b></td></tr>' +
        '<tr><td>simply at random</td><td>' + Math.round(firstUniform).toLocaleString() + '</td><td>' + (100 * mean(eu)).toFixed(1) + '%</td><td><b>' + (100 * rms(eu)).toFixed(1) + '%</b></td></tr></table>' +
        '<p>Each time ' + k + ' of ' + n.toLocaleString() + ' were kept. In the first try the bar was at ' + shown.tau.toFixed(1) + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>keep <select id="psk"><option>30</option><option selected>100</option><option>300</option><option>1000</option></select></label>
  <button onClick="psRun()">Choose again</button>
  <button onClick="psData()">Other invoices</button>
  <div id="psout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/1314690.1314696">Priority Sampling for Estimation of Arbitrary Subset Sums</a> - Duffield, Lund and Thorup (2007), the journal version with the variance analysis.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/1132516.1132539">The DLT Priority Sampling Is Essentially Optimal</a> - Szegedy (STOC 2006).</li>',
]
page('priority-sampling/index.html', 'Priority Sampling', body, 'cores/priority-sampling.js', demo_js, demo_html, 'psData();', further)
