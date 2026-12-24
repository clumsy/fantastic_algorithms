import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A long novel is to be bound in ten volumes of about the same thickness.
Where does the last volume begin? Now the author adds a chapter at the
end. The last volume may begin a little later than before, but surely not
earlier.</p>
<p>That remark is all the divide and conquer optimisation needs. It speeds
up dynamic programs that split a sequence into $k$ consecutive groups:
$$dp[g][i] = \min_{j \le i} \big( dp[g-1][j] + \text{cost}(j, i) \big),$$
the cheapest way to cut the first $i$ items into $g$ groups, the last of
them holding items $j$ to $i - 1$. Done directly each layer takes
$O(n^2)$ time, $O(kn^2)$ in all. When the best $j$ moves right as $i$
does, a recursion that computes the middle entry first fills a layer in
$O(n \log n)$. Partitioning work among $k$ machines, cutting a text into
lines or pages, grouping values into $k$ intervals for a histogram or a
colour palette, and $k$-means on a line all have this shape. I like it
because the speed-up comes from one fact about where the answers lie,
not from any data structure.</p>

<h3 id="k-means-on-a-line">$k$-Means on a Line</h3>
<p>In general $k$-means clustering is NP-hard, but for numbers on a line
it can be solved exactly. Sort the points; an optimal clustering cuts the
sorted order into $k$ runs, since swapping two points between clusters
that interleave never costs more. The cost of a run is the sum of
squared distances from its mean,
$$\text{cost}(j, i) = \sum_{t=j}^{i-1} x_t^2 - \frac{1}{i - j}\Big(\sum_{t=j}^{i-1} x_t\Big)^2,$$
which prefix sums of $x$ and $x^2$ give in $O(1)$. Wang and Song's
<em>Ckmeans.1d.dp</em> computes exactly this DP.</p>

<h3 id="monotone-splits">Monotone Splits</h3>
<p>Let $\text{opt}(i)$ be the $j$ that achieves the minimum for $i$, the
leftmost one if there are ties. For many cost functions,
$\text{opt}(i) \le \text{opt}(i + 1)$: with one more point to cover, the
last group never starts earlier. A sufficient condition is the
<em>quadrangle inequality</em>,
$\text{cost}(a, c) + \text{cost}(b, d) \le \text{cost}(a, d) + \text{cost}(b, c)$
for $a \le b \le c \le d$, which the cluster cost above satisfies. It
says that two overlapping intervals cost no more than the outer one plus
the inner one.</p>
<p>Say there are $100$ positions. Do number $50$ first, and suppose its
last group starts best at $20$. Then number $25$ need only try the starts
up to $20$, and number $75$ only those from $20$ on. Nobody looks at the
whole range again.</p>
<p>Monotonicity is what the recursion uses. To fill $dp[g][lo..hi]$,
knowing that their best splits lie in $[\text{optLo}, \text{optHi}]$,
compute the middle entry $mid$ by trying every $j$ in that range. Then
the entries left of $mid$ need only $j \le \text{opt}(mid)$, and those to
the right only $j \ge \text{opt}(mid)$. The two halves share only one
candidate, so each level of the recursion scans about $n$ candidates
in all. There are $\log n$ levels, so the layer costs
$O(n \log n)$:</p>
<img src="img/opt.svg" alt="opt(i) against i as a rising staircase of red dots; blue bars show the narrow ranges of j each recursive call scans, well inside the shaded triangle j at most i that the plain DP scans" style="display: block; width: 60%; margin: 2em auto;"/>

<h3 id="relatives">Relatives</h3>
<p>Knuth's optimisation, used for <a href="../optimal-bst/index.html">Optimal Binary Search Trees</a>, relies on a stronger monotonicity across both
indices and brings interval DPs from $O(n^3)$ to $O(n^2)$. <a href="../convex-hull-trick/index.html">Convex Hull Trick</a> applies
when the cost splits into a product of a term in $j$ and a term in $i$.
The SMAWK algorithm finds all row minima of a totally monotone matrix in
$O(n)$ and brings each layer here down to linear time. Aggarwal and
others showed in 1987 that it applies to many geometric problems too.
The divide and conquer version is the simplest of these, at the price of
a $\log n$ factor.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>layer(prev) {                                  # prev = dp[g - 1]
  solve(lo, hi, optLo, optHi) {
    if lo > hi: return
    mid <- (lo + hi) / 2
    cur[mid], opt[mid] <- min over j in [optLo, min(mid, optHi)] of prev[j] + cost(j, mid)
    solve(lo, mid - 1, optLo, opt[mid])
    solve(mid + 1, hi, opt[mid], optHi)
  }
  solve(0, n, 0, n)
  return cur
}

dp[1][i] <- cost(0, i);  for g in 2 .. k: dp[g] <- layer(dp[g - 1])
</code></pre>

<h3 id="demo">Demo</h3>
<p>The number line shows random points from a few clumps and their
optimal clusters for the chosen $k$. Step through the recursive calls of
the last layer: each one scans the blue range of $j$ for its middle $i$
and narrows the ranges of the calls below it. The growth chart times
the $O(kn^2)$ DP against the divide and conquer one for $k = 8$.</p>
'''
demo_js = ESC + r'''

const DC_CODE = ['dp[1][i] = cost(0, i); earlier layers computed', 'solve(lo, hi): scan j in [optLo, optHi] for mid', 'recurse left with j <= opt(mid), right with j >= opt(mid)', 'the layer is done: dp[k][n] is the answer'];
const DC_COLORS = ['blue', 'red', 'green', 'darkorange', 'purple', 'teal', 'brown', 'gray'];
let dcPlayer = null, dcX = [], dcK = 3, dcRes = null;
function dcDraw(f) {
    const x = dcX, n = x.length, W = 480;
    const lo = x[0], hi = x[n - 1], X = v => 20 + (v - lo) / (hi - lo || 1) * (W - 40);
    let svg = '<svg viewBox="0 0 ' + W + ' 60" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the points and their clusters">';
    svg += '<line x1="10" y1="30" x2="' + (W - 10) + '" y2="30" stroke="#999999"/>';
    const g = dcRes.groups;
    x.forEach((v, i) => { let c = 0; while (c + 1 < g.length && g[c + 1] <= i) c++; svg += '<circle cx="' + X(v).toFixed(1) + '" cy="30" r="4" fill="' + (f.final ? DC_COLORS[c % 8] : '#999999') + '" fill-opacity="0.7"/>'; });
    svg += '</svg>';
    // the opt(i) grid of the last layer
    const C = Math.min(9, Math.floor(400 / (n + 1))), L = 30, T = 10, px = i => L + i * C, py = j => T + (n - j) * C;
    let grid = '<svg viewBox="0 0 ' + (L + (n + 1) * C + 10) + ' ' + (T + (n + 1) * C + 20) + '" width="' + (L + (n + 1) * C + 10) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="opt(i) and the ranges scanned">';
    grid += '<path d="M' + px(0) + ',' + py(0) + ' L' + px(n) + ',' + py(0) + ' L' + px(n) + ',' + py(n) + ' Z" fill="#999999" fill-opacity="0.15" stroke="#999999" stroke-dasharray="5,2"/>';
    f.calls.forEach(c => grid += '<line x1="' + px(c.mid) + '" y1="' + py(c.optLo) + '" x2="' + px(c.mid) + '" y2="' + py(c.optHi) + '" stroke="blue" stroke-width="1.2" stroke-opacity="0.5"/>');
    if (f.cur) {
        const c = f.cur;
        grid += '<rect x="' + (px(c.lo) - C / 2) + '" y="' + (py(c.optHi) - C / 2) + '" width="' + (c.hi - c.lo + 1) * C + '" height="' + (c.optHi - c.optLo + 1) * C + '" fill="none" stroke="red" stroke-width="1.5"/>';
        grid += '<line x1="' + px(c.mid) + '" y1="' + py(c.optLo) + '" x2="' + px(c.mid) + '" y2="' + py(c.optHi) + '" stroke="blue" stroke-width="2.5"/>';
    }
    f.calls.concat(f.cur ? [f.cur] : []).forEach(c => grid += '<circle cx="' + px(c.mid) + '" cy="' + py(c.opt) + '" r="' + Math.max(2, C / 3) + '" fill="red"/>');
    grid += '<g transform="translate(' + px(n / 2) + ',' + (T + (n + 1) * C + 14) + ')">' + /*math 11 gray middle i\text{, with }\operatorname{opt}(i)\text{ above it}*/'' + '</g>';
    return svg + grid + '</svg>';
}
function dcRun() {
    dcK = +document.getElementById('dck').value;
    const frames = [], calls = [];
    let scanned = 0;
    dcRes = kmeansDC(dcX, dcK, c => { if (c.g !== dcK) return; scanned += c.optHi - c.optLo + 1; frames.push({ line: 1, cur: c, calls: calls.slice(), note: 'i in [' + c.lo + ', ' + c.hi + ']: for i = ' + c.mid + ' try j from ' + c.optLo + ' to ' + c.optHi + '; the best is ' + c.opt + ', so the left half scans up to ' + c.opt + ' and the right half from ' + c.opt }); calls.push(c); });
    const n = dcX.length;
    frames.unshift({ line: 0, cur: null, calls: [], note: n + ' points, k = ' + dcK + ': layer ' + dcK + ' of the DP, the earlier layers already done' });
    const q = kmeansQuadratic(dcX, dcK);
    frames.push({ line: 3, cur: null, calls, final: true, note: 'cost ' + dcRes.cost.toFixed(1) + ' (the O(kn^2) DP agrees: ' + q.cost.toFixed(1) + '); this layer scanned ' + scanned + ' candidates instead of ' + (n + 1) * (n + 2) / 2 });
    if (!dcPlayer) dcPlayer = new Player(document.getElementById('dcplayer'), { code: DC_CODE, frames: [], draw: dcDraw });
    dcPlayer.load(frames);
    dcPlayer.go(1e9);
}
function dcRandom() {
    const clumps = 2 + Math.floor(Math.random() * 4), centres = Array.from({ length: clumps }, () => Math.random() * 100);
    dcX = Array.from({ length: 40 }, () => { const c = centres[Math.floor(Math.random() * clumps)]; return c + (Math.random() + Math.random() + Math.random() - 1.5) * 6; }).sort((a, b) => a - b);
    dcRun();
}
function dcGrowth() {
    growthChart(document.getElementById('dcgrowth'), { sizes: [500, 2000, 8000],
        make: n => Array.from({ length: n }, () => Math.random() * 1000).sort((a, b) => a - b),
        methods: [{ name: 'divide and conquer', run: x => kmeansDC(x, 8).cost, order: n => n * Math.log2(n) },
                  { name: 'O(kn^2) DP', run: x => kmeansQuadratic(x, 8).cost, order: n => n * n }],
        same: (a, b) => Math.abs(a - b) <= 1e-6 * Math.max(1, Math.abs(b)) });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <label>clusters k <select id="dck" onchange="dcRun()"><option>2</option><option selected>3</option><option>4</option><option>6</option></select></label>
  <button onClick="dcRandom()">Random points</button>
  <div id="dcplayer"></div>
  <div id="dcgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.32614/RJ-2011-015">Ckmeans.1d.dp: Optimal k-means Clustering in One Dimension by Dynamic Programming</a> - Wang and Song (2011).</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF01840359">Geometric Applications of a Matrix-Searching Algorithm</a> - Aggarwal, Klawe, Moran, Shor and Wilber (1987), SMAWK.</li>',
 '<li><a href="../optimal-bst/index.html">Optimal Binary Search Trees</a> - Knuth\'s optimisation, the interval relative.</li>',
 '<li><a href="../convex-hull-trick/index.html">Convex Hull Trick</a> - another way to speed up the same kind of transition.</li>',
]
page('divide-and-conquer-dp/index.html', 'Divide and Conquer DP Optimisation', body, 'cores/divide-and-conquer-dp.js', demo_js, demo_html, 'dcRandom(); dcGrowth();', further)
