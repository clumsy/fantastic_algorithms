import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two friends rank the same hundred films. How far apart are their
tastes? Count the pairs of films that they put in opposite order. For a
hundred films that means looking at $4{,}950$ pairs, and for a million
items at five hundred billion.</p>
<p>Such pairs are the inversions of a sequence: positions $i < j$ with
$a_i > a_j$. Merge sort counts them in $O(n \log n)$ time, without
looking at every pair. The count says
how far a sequence is from sorted: it is the number of swaps of
neighbours that insertion sort or bubble sort would make. Between two
rankings of the same items it is <em>Kendall's tau distance</em>, the
number of pairs on which they disagree, which is how statisticians
compare the orders of two judges and how search engines compare result
lists. I'm fond of it because the count falls out of merge sort for
free, at the moment an element overtakes a queue.</p>

<h3 id="pairs-that-disagree">Pairs That Disagree</h3>
<p>Two judges rank the same six wines. Draw the first ranking above the
second and join each wine to itself: two lines cross exactly when the
judges order that pair differently. Reading the first judge's order in
the second judge's positions gives a sequence whose inversions are
those pairs:</p>
<img src="img/crossings.svg" alt="six wines ranked by two judges, joined by lines; three pairs of red lines cross" style="display: block; width: 80%; margin: 2em auto;"/>
<p>Kendall's rank correlation turns the count $d$ into a number from
$-1$ to $1$: $\tau = 1 - 2d / \binom{n}{2}$, which is $1$ for identical
rankings, $-1$ for reversed ones and near $0$ for unrelated ones.</p>

<h3 id="counting-while-merging">Counting While Merging</h3>
<p>Split the sequence in halves and count the inversions inside each
half recursively, sorting each half on the way. The inversions left to
count are pairs with one element in each half. While merging the two
sorted halves, an element of the right half is placed before every
element of the left half that is still waiting, and those are exactly
the larger elements that came before it. Adding the number still
waiting each time the right half supplies the next element counts every
crossing pair once. The merge stays linear, so the total is
$T(n) = 2T(n/2) + O(n) = O(n \log n)$; Knight's 1966 method for Kendall's
tau is this algorithm.</p>
<p>Merge $2, 5, 8$ with $1, 6, 7$. The $1$ goes first and jumps ahead of
three waiting elements. Then $2$ and $5$ go. The $6$ jumps ahead of the
$8$, and so does the $7$. That makes $3 + 1 + 1 = 5$ inversions across
the middle, after a single pass.</p>
<p>The same merge also gives each element's own share, how many larger
elements precede it and how many smaller ones follow, by charging the
waiting elements to the one that overtakes them and the overtaking count
to each waiting element. A random sequence has $n(n - 1)/4$ inversions
on average: on a million random numbers the demo's code found $99.9\%$
of that.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>count(a[lo..hi)) {                       # sorts a[lo..hi) and returns its inversions
  if hi - lo < 2 then return 0
  mid <- (lo + hi) / 2
  inv <- count(a[lo..mid)) + count(a[mid..hi))
  merge the halves: i in the left, j in the right {
    if a[i] <= a[j] then take a[i]
    else { take a[j]; inv <- inv + (mid - i) }   # a[j] overtakes mid - i waiting elements
  }
  return inv
}

kendall_distance(r1, r2) = count(the positions in r2 of r1's items, in r1's order)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can compare two rankings of the same items, separated by
spaces, or shuffle one. Discordant pairs are joined by red lines.</p>
'''
demo_js = ESC + r'''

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
    out.innerHTML = svg + '</svg><p><b>' + d + '</b> of ' + pairs + ' pairs ordered differently; Kendall\'s tau = ' + tau.toFixed(3) + '. Per item, discordant pairs: ' + r1.map((x, i) => escapeHtml(x) + ' ' + (v.left[i] + v.right[i])).join(', ') + '.</p>';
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
<div id="demo">
  <label>ranking 1 <input type="text" id="iv1" value="A B C D E F G H" size="34" oninput="ivRun()" /></label><br/>
  <label>ranking 2 <input type="text" id="iv2" value="C A B E D H F G" size="34" oninput="ivRun()" /></label>
  <button onClick="ivShuffle()">Shuffle</button>
  <div id="ivout"></div>
  <p>The growth chart counts the inversions of $n$ random numbers by merge sort and by checking every pair.</p>
  <div id="ivgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1093/biomet/30.1-2.81">A New Measure of Rank Correlation</a> - Kendall (1938), the tau coefficient.</li>',
 '<li><a rel="external" href="https://doi.org/10.1080/01621459.1966.10480879">A Computer Method for Calculating Kendall\'s Tau with Ungrouped Data</a> - Knight (1966), the merge sort count.</li>',
 '<li><a href="../patience-sorting/index.html">Patience Sorting</a> - another measure of sortedness, the longest increasing subsequence.</li>',
]
page('counting-inversions/index.html', 'Counting Inversions', body, 'cores/counting-inversions.js', demo_js, demo_html, 'ivRun(); ivGrowth();', further)
