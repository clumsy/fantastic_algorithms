import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A shop earns money on some days and loses money on others. When was its
best stretch? You could compare every first day with every last day, half a
million pairs in $1{,}000$ days. Or you read through the book once, and
whenever things have gone so badly that the profit since the start of the
stretch is gone, you start a new one.</p>
<p>This post describes the maximum subarray problem: in an array of numbers, some negative, find the
contiguous stretch with the largest sum. Kadane's algorithm solves it in one pass with two variables.</p>
<p>Ulf
Grenander posed the two-dimensional version in 1977, as the brightest rectangle of a digitised picture, and the
one-dimensional problem became the running example of Jon Bentley's 1984 Programming Pearls column, which traced
it from a cubic method through quadratic and $O(n \log n)$ ones to Kadane's linear scan. It answers the best period
to have held a stock, given daily changes, the strongest stretch of a signal above its mean, and the highest-scoring
local alignment in a sequence of scores.</p>
<p>I like it because the obvious method looks at every pair of endpoints,
and one line of reasoning about where a best run can start removes all but one of them.</p>

<h3 id="kadanes-scan">Kadane's Scan</h3>
<p>Let $r_i$ be the best sum of a subarray that ends exactly at position $i$. Such a subarray either is $a_i$ alone, or
extends the best one ending at $i - 1$, so $r_i = a_i + \max(r_{i-1}, 0)$: a run that has gone negative is never worth
keeping, and the scan restarts. The answer is the largest $r_i$.</p>
<p>For $-2, 1, -3, 4, -1, 2, 1, -5, 4$ the values of $r_i$ are $-2, 1, -2, 4, 3, 5, 6, 1, 5$. The largest is
$6$, from the run $4, -1, 2, 1$. Remembering where the current run started gives
the range as well as the sum:</p>
<img src="img/scan.svg" alt="an array of twelve values as bars above and below zero, with the best sum of a run ending at each position drawn as an orange line that restarts whenever it would begin below zero; the best run, from the third to the sixth value with sum 6, is shaded green" style="display: block; width: 85%; margin: 2em auto;"/>
<p>The divide and conquer that Bentley's column described first splits the array in half. The best run lies in
the left half, in the right half, or crosses the middle, and the crossing one is the best suffix of the left half
plus the best prefix of the right, found in linear time, so the whole takes $O(n \log n)$. It is slower, but it
combines: <a href="../segment-tree/index.html">Segment Trees with Lazy Propagation</a> that stores for each node its total, best prefix, best
suffix and best run answers the question for any range of the array, under updates, in $O(\log n)$.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>Read the array as the daily changes of a share price, and plot the running
total as the price. The sum of a stretch is the price at its end minus the
price before its start, so the best stretch is the best trade: buy once and
sell once later. While walking through the days, remember the lowest price
seen so far and check what selling today would earn. The best of those
earnings is the answer. This is Kadane's scan in other words. The run that
Kadane restarts when it drops below zero is the price falling below its
previous low:</p>
<img src="img/price.svg" alt="the running total of the example array as a price chart; the lowest point before the peak is -1 after the second day, marked buy, and the price 5 four days later is marked sell; the rise of 6 is the best stretch, days 3 to 6" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="variants">Variants</h3>
<p>On a circular array a best run may wrap around the end. Then its complement is a run that does not wrap, and
the wrapping run's sum is the total minus that complement, so the best wrapping run is the total minus the
<em>worst</em> non-wrapping run, another Kadane scan on the negated array. The one exception is when every number is
negative, and the complement would be the whole array.</p>
<p>With a minimum length $L$, use <a href="../prefix-sums/index.html">Prefix Sums and Difference Arrays</a> $P$: the best run ending at
$r$ is $P_r - \min_{l \le r - L} P_l$, and the minimum can be carried along as $r$ grows. With a maximum length
instead, the minimum is over a sliding window, which a monotonic queue maintains in $O(1)$ per step.</p>
<p>In two dimensions, fix the top and bottom rows of the rectangle, add up each column between them, and run
Kadane's scan on those $m$ column sums. With $n$ rows that is $n(n+1)/2$ scans, $O(n^2 m)$ in all. For a square
matrix that is cubic, and no algorithm faster by a polynomial factor is known.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>max_subarray(a[0..n-1]) {
  best <- -infinity; run <- 0
  for i in 0..n-1 {
    if run <= 0: run <- a[i]; start <- i   # a negative run never helps
    else: run <- run + a[i]
    if run > best: best <- run; range <- [start, i]
  }
  return best, range
}

max_circular(a) = max(max_subarray(a), total(a) + max_subarray(-a))   # unless all are negative
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type numbers separated by spaces or commas, or draw random ones. The scan is shown step by step: the run
ending at each position, when it restarts, and the best run so far.</p>
'''
demo_js = ESC + r'''

let kdPlayer = null;
const KD_CODE = ['for each position i', '  the run so far is not positive: restart at a[i]', '  otherwise add a[i] to the run', '  a new best run', 'done'];
function kdDraw(f) {
    const a = f.a, n = a.length, m = Math.max(1, ...a.map(Math.abs), ...f.runs.map(Math.abs)), W = 480, w = Math.min(40, (W - 20) / n), H = 220, y0 = H / 2, u = (H / 2 - 20) / m;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the array and the running sum">';
    if (f.best) svg += '<rect x="' + (10 + f.best[0] * w) + '" y="0" width="' + ((f.best[1] - f.best[0]) * w) + '" height="' + H + '" fill="#2e7d32" fill-opacity="0.12"/>';
    if (f.i !== undefined) svg += '<rect x="' + (10 + f.start * w) + '" y="0" width="' + ((f.i + 1 - f.start) * w) + '" height="' + H + '" fill="darkorange" fill-opacity="0.1"/>';
    svg += '<line x1="5" y1="' + y0 + '" x2="' + (W - 5) + '" y2="' + y0 + '" stroke="gray"/>';
    a.forEach((x, i) => svg += '<rect x="' + (10 + i * w + 2) + '" y="' + (x > 0 ? y0 - x * u : y0) + '" width="' + (w - 4) + '" height="' + Math.abs(x) * u + '" fill="' + (x > 0 ? '#2962ff' : '#d63031') + '" fill-opacity="0.35"/>');
    if (f.runs.length) svg += '<polyline points="' + f.runs.map((r, i) => (10 + i * w + w / 2) + ',' + (y0 - r * u)).join(' ') + '" fill="none" stroke="darkorange" stroke-width="2.5"/>';
    return svg + '</svg>';
}
// the question before a step (player.js)
function kdAsk(f, g) {
    if ((g.line !== 1 && g.line !== 2) || !f.runs.length) return null;
    return { q: 'The run so far has the sum ' + f.runs[f.runs.length - 1] + '. The next number is ' + g.a[g.i] + '. Add it to the run, or start a new run with it?', a: ['add it', 'start a new run'], right: g.line === 2 ? 0 : 1,
        why: 'Only the run so far matters. If its sum is positive, it helps whatever comes next, and otherwise it doesn’t.' };
}

function kdLoad(a) {
    const frames = [{ line: 0, a, runs: [], note: a.length + ' numbers' }];
    let run = 0, best = -Infinity, bestR = null, start = 0; const runs = [];
    a.forEach((x, i) => {
        const restart = run <= 0;
        if (restart) { run = x; start = i; } else run += x;
        runs.push(run);
        frames.push({ line: restart ? 1 : 2, a, runs: runs.slice(), i, start, best: bestR, note: 'i = ' + i + ': ' + (restart ? 'restart, run = ' + x : 'run = ' + run) });
        if (run > best) { best = run; bestR = [start, i + 1]; frames.push({ line: 3, a, runs: runs.slice(), i, start, best: bestR, note: 'new best ' + best + ' from position ' + start + ' to ' + i }); }
    });
    const c = maxCircular(a);
    frames.push({ line: 4, a, runs, best: bestR, note: 'best run ' + best + ', positions ' + bestR[0] + ' to ' + (bestR[1] - 1) + '; on a circle the best is ' + c });
    if (!kdPlayer) kdPlayer = new Player(document.getElementById('kdplayer'), { code: KD_CODE, frames: [], draw: kdDraw, ask: kdAsk });
    kdPlayer.load(frames);
}
function kdRun() {
    const txt = document.getElementById('kdin').value.trim(), a = txt.split(/[\s,]+/).filter(Boolean).map(Number);
    if (!a.length || a.length > 60 || a.some(x => !Number.isFinite(x) || Math.abs(x) > 1e6)) { document.getElementById('kdplayer').textContent = 'Use 1 to 60 numbers between -1,000,000 and 1,000,000.'; kdPlayer = null; return; }
    kdLoad(a);
}
function kdRandom() { document.getElementById('kdin').value = Array.from({ length: 16 }, () => Math.floor(Math.random() * 19) - 9).join(' '); kdRun(); }
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  numbers <input id="kdin" value="2 -3 4 -1 2 1 -5 3 -2 4 -6 1" size="40"/> <button onClick="kdRun()">Scan</button> <button onClick="kdRandom()">Random</button>
  <div id="kdplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/358234.381162">Programming Pearls: Algorithm Design Techniques</a> - Bentley (1984), Communications of the ACM: the problem\'s history from cubic to linear.</li>',
 '<li><a rel="external" href="https://naverniouk.com/tools/">Igor Naverniouk\'s code archive</a> - maximumSum() in library.cpp.</li>',
]
page('maximum-subarray/index.html', 'Maximum Subarray Sum', body, 'cores/maximum-subarray.js', demo_js, demo_html, 'kdRun();', further)
