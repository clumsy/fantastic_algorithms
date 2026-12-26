import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Six people stand in a queue. Their tickets say $5$, $2$, $8$, $7$, $1$ and
$6$. How mixed up is this queue?</p>
<p>Count the pairs who stand the wrong way round, with the larger number in
front. The $5$ stands in front of the $2$, so that is one such pair. There are
$8$ of them, out of $15$ pairs. In a sorted queue there would be none, and in
one that is exactly backwards all $15$.</p>
<p>Such a pair is called an inversion. Counting them also tells how much two
people disagree. If two friends rank the same hundred films, count the pairs of
films that they put in opposite order.</p>
<p>You could look at every pair. For a hundred films that is $4{,}950$ pairs, but
for a list of a million it is five hundred billion. Merge sort finds the same
number while it sorts, and touches each element only about $20$ times.</p>
<p>I'm fond of it because the count falls out of merge sort for free, at the
moment somebody jumps the queue.</p>

<h3 id="pairs-the-wrong-way-round">Pairs the Wrong Way Round</h3>
<p>Go through the queue from the front. For each person, look for smaller numbers
further back:</p>
<table class="steps">
<thead><tr><th>ticket</th><th>smaller, further back</th><th>pairs</th></tr></thead>
<tbody>
<tr><td>5</td><td>2, 1</td><td class="result">2</td></tr>
<tr><td>2</td><td>1</td><td class="result">1</td></tr>
<tr><td>8</td><td>7, 1, 6</td><td class="result">3</td></tr>
<tr><td>7</td><td>1, 6</td><td class="result">2</td></tr>
<tr><td>1</td><td>none</td><td class="result">0</td></tr>
<tr><td>6</td><td>none</td><td class="result">0</td></tr>
</tbody>
</table>
<p>Together that is $2 + 1 + 3 + 2 = 8$.</p>
<p><b>What the number means.</b> Suppose that only neighbours may swap places. If
two neighbours stand the wrong way round and swap, that pair is right. No other
pair changes, because everybody else is still in front of both or behind both. So
a swap never removes more than one wrong pair. This queue can be sorted with $8$
swaps, and not with fewer.</p>

<h3 id="counting-while-merging">Counting While Merging</h3>
<p>Cut the queue in the middle: $5, 2, 8$ in the front half and $7, 1, 6$ in the
back half. Every wrong pair is now of one of three kinds. Both people are in the
front half, or both are in the back half, or there is one in each.</p>
<p>The first two kinds are the same question about a shorter queue. In the front
half there is $1$ wrong pair, and in the back half there are $2$. Only the pairs
across the middle need a new idea.</p>
<p><b>Sort each half first.</b> The halves become $2, 5, 8$ and $1, 6, 7$. That
doesn't spoil the pairs across the middle. Whoever was in the front half still
counts as standing in front of everybody in the back half.</p>
<p><b>Then merge them.</b> Compare the first person of each half, and let the
smaller number go. Do this again and again:</p>
<table class="steps">
<thead><tr><th>first in each half</th><th>goes</th><th>jumps ahead of</th><th>pairs</th></tr></thead>
<tbody>
<tr><td>2 and 1</td><td>1</td><td>2, 5, 8</td><td class="result">3</td></tr>
<tr><td>2 and 6</td><td>2</td><td></td><td></td></tr>
<tr><td>5 and 6</td><td>5</td><td></td><td></td></tr>
<tr><td>8 and 6</td><td>6</td><td>8</td><td class="result">1</td></tr>
<tr><td>8 and 7</td><td>7</td><td>8</td><td class="result">1</td></tr>
<tr><td>8</td><td>8</td><td></td><td></td></tr>
</tbody>
</table>
<p>Look at the first line. The $1$ comes from the back half and goes first. So it
jumps ahead of everybody who is still waiting in the front half: $2$, $5$ and
$8$. All three stood in front of it, and all three are larger. That makes three
wrong pairs, found with a single comparison.</p>
<p>When somebody from the front half goes, there is nothing to count. They only go
ahead of people who stood behind them anyway.</p>
<p>So there are $3 + 1 + 1 = 5$ wrong pairs across the middle. With the $1$ and the
$2$ inside the halves, that is $8$ again.</p>
<p>How do you sort and count each half? In the same way: cut it in the middle,
until there is only one person left in each piece. One person alone can't stand
the wrong way round.</p>

<h3 id="why-it-is-fast">Why It Is Fast</h3>
<p>A list of a million is cut in half about $20$ times until only single elements
are left. On each of these $20$ levels, every element moves once. That is $20$
million moves instead of five hundred billion pairs, or $25{,}000$ times less
work.</p>
<p>For a list of $n$ elements, two halves have to be sorted, and merging them takes
$O(n)$ steps. So the time is $T(n) = 2T(n/2) + O(n)$, which is $O(n \log n)$.</p>
<p>If two people have the same number, they aren't the wrong way round. So on a tie
the one from the front half goes first, and nothing is counted.</p>

<h3 id="comparing-two-rankings">Comparing Two Rankings</h3>
<p>Two judges rank the same six wines. The first one says $A, B, C, D, E, F$, and
the second one says $C, A, B, E, D, F$. Write both rankings down and join each wine
to itself. Two lines cross exactly when the judges disagree about that pair:</p>
<img src="img/crossings.svg" alt="six wines ranked by two judges, joined by lines; the lines of A and C, of B and C, and of D and E cross; above the first ranking stand the places that the second judge gives: 2, 3, 1, 5, 4, 6" style="display: block; width: 80%; margin: 2em auto;"/>
<p>To count the crossings, turn them into a queue. Take the wines in the first
judge's order, and give each one a ticket: its place with the second judge. $A$ is
second there, $B$ is third, $C$ is first, and so on. The tickets are $2, 3, 1, 5, 4,
6$, and three pairs stand the wrong way round: $2$ and $1$, $3$ and $1$, $5$ and
$4$. These are the three crossings.</p>
<p>This count is called <em>Kendall's tau distance</em>. Statisticians often turn it
into a number between $-1$ and $1$:
$$\tau = 1 - 2 \cdot \frac{\text{opposite pairs}}{\text{all pairs}}.$$
Here it is $1 - 2 \cdot 3 / 15 = 0.6$. Equal rankings give $1$, reversed ones give
$-1$, and rankings that have nothing to do with each other give about $0$. Knight
described the count by merge sort in 1966, for exactly this purpose.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># sorts a[lo..hi), returns its number of wrong pairs
count(a[lo..hi)) {
  if hi - lo < 2: return 0
  mid <- (lo + hi) / 2
  wrong <- count(a[lo..mid)) + count(a[mid..hi))
  # a[i] leads the front half, a[j] the back half
  while both halves have somebody waiting {
    if a[i] <= a[j]: take a[i]
    else {
      # a[j] jumps ahead of mid - i people
      take a[j]
      wrong <- wrong + (mid - i)
    }
  }
  take the rest
  return wrong
}

# for each item of r1, in order, its place in r2
kendall_distance(r1, r2) = count(places of r1 in r2)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type the tickets of a queue and see every merge of a front half with a back half:
who jumps ahead of whom, and how many wrong pairs that makes.</p>
<p>Below that, compare two rankings of the same items, or shuffle one. The items that
the rankings disagree about have red lines.</p>
'''
demo_js = ESC + r'''

function ivQueue() {
    const out = document.getElementById('ivsteps'), a = document.getElementById('ivq').value.trim().split(/[\s,]+/).filter(Boolean).map(Number);
    if (a.length < 2 || a.length > 16 || a.some(x => !Number.isFinite(x))) { out.innerHTML = '<p>Type 2 to 16 numbers, separated by spaces.</p>'; return; }
    const steps = mergeSteps(a), total = steps.reduce((sum, s) => sum + s.count, 0);
    out.innerHTML = '<table class="ivtab"><tr><th>front</th><th>back</th><th>jumps ahead of</th><th>pairs</th></tr>' +
        steps.map(s => '<tr><td>' + s.left.join(', ') + '</td><td>' + s.right.join(', ') + '</td><td>' + s.jumps.map(j => '<b>' + j[0] + '</b>: ' + j[1].join(', ')).join('<br>') + '</td><td>' + s.count + '</td></tr>').join('') +
        '</table><p><b>' + total + '</b> of ' + a.length * (a.length - 1) / 2 + ' pairs stand the wrong way round.</p>';
}
function ivRun() {
    const r1 = document.getElementById('iv1').value.trim().split(/\s+/).filter(Boolean), r2 = document.getElementById('iv2').value.trim().split(/\s+/).filter(Boolean);
    const out = document.getElementById('ivout');
    if (r1.length !== r2.length || new Set(r1).size !== r1.length || r1.some(x => !r2.includes(x))) { out.innerHTML = '<p>Both rankings need the same items, each once.</p>'; return; }
    const n = r1.length, pos = new Map(r2.map((x, i) => [x, i])), seq = r1.map(x => pos.get(x)), d = kendallDistance(r1, r2), v = inversionVectors(seq);
    const DX = Math.min(64, 620 / Math.max(1, n)), X0 = 30, YA = 24, YB = 140, W = X0 * 2 + (n - 1) * DX;
    let svg = '<svg viewBox="0 0 ' + W + ' 166" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the two rankings joined by lines">';
    r1.forEach((x, i) => { const bad = v.left[i] + v.right[i] > 0; svg += '<line x1="' + (X0 + i * DX) + '" y1="' + (YA + 14) + '" x2="' + (X0 + pos.get(x) * DX) + '" y2="' + (YB - 14) + '" stroke="' + (bad ? 'red' : '#999999') + '" stroke-width="' + (bad ? 2 : 1) + '"/>'; });
    [[r1, YA], [r2, YB]].forEach(([row, y]) => row.forEach((x, i) => svg += '<circle cx="' + (X0 + i * DX) + '" cy="' + y + '" r="14" fill="white" stroke="black"/><text x="' + (X0 + i * DX) + '" y="' + (y + 5) + '" text-anchor="middle" font-size="' + (x.length > 2 ? 10 : 13) + '">' + escapeHtml(x) + '</text>'));
    const pairs = n * (n - 1) / 2, tau = kendallTau(r1, r2);
    out.innerHTML = svg + '</svg><p><b>' + d + '</b> of ' + pairs + ' pairs are in opposite order, so Kendall\'s tau is ' + tau.toFixed(3) + '. Pairs per item: ' + r1.map((x, i) => escapeHtml(x) + ' ' + (v.left[i] + v.right[i])).join(', ') + '.</p>';
}
function ivShuffle() {
    const r = document.getElementById('iv1').value.trim().split(/\s+/);
    for (let i = r.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [r[i], r[j]] = [r[j], r[i]]; }
    document.getElementById('iv2').value = r.join(' ');
    ivRun();
}
function ivGrowth() {
    growthChart(document.getElementById('ivgrowth'), { sizes: [1000, 10000, 100000],
        make: n => Array.from({ length: n }, () => Math.random()),
        methods: [{ name: 'merge sort', run: a => countInversions(a), order: n => n * Math.log2(n) },
                  { name: 'every pair', run: a => { let c = 0; for (let i = 0; i < a.length; i++) for (let j = i + 1; j < a.length; j++) if (a[i] > a[j]) c++; return c; }, order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<style>.ivtab { border-collapse: collapse; font-size: 0.85em; margin: 0.5em 0; } .ivtab td, .ivtab th { padding: 0.1em 0.7em; text-align: left; vertical-align: top; line-height: 1.6; }</style>
<div id="demo">
  <label>queue <input type="text" id="ivq" value="5 2 8 7 1 6" size="34" oninput="ivQueue()" /></label>
  <div id="ivsteps"></div>
  <label>ranking 1 <input type="text" id="iv1" value="A B C D E F G H" size="34" oninput="ivRun()" /></label><br/>
  <label>ranking 2 <input type="text" id="iv2" value="C A B E D H F G" size="34" oninput="ivRun()" /></label>
  <button onClick="ivShuffle()">Shuffle</button>
  <div id="ivout"></div>
  <p>How long does it take to count the wrong pairs of up to $100{,}000$ random numbers, by merge sort and by looking at every pair?</p>
  <div id="ivgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1093/biomet/30.1-2.81">A New Measure of Rank Correlation</a> - Kendall (1938), the tau coefficient.</li>',
 '<li><a rel="external" href="https://doi.org/10.1080/01621459.1966.10480879">A Computer Method for Calculating Kendall\'s Tau with Ungrouped Data</a> - Knight (1966), the merge sort count.</li>',
 '<li><a href="../patience-sorting/index.html">Patience Sorting</a> - another measure of sortedness, the longest increasing subsequence.</li>',
]
page('counting-inversions/index.html', 'Counting Inversions', body, 'cores/counting-inversions.js', demo_js, demo_html, 'ivQueue(); ivRun(); ivGrowth();', further)
