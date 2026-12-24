import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Eight piles of sand stand in a row, and you may only merge neighbours.
Each merge costs as much as the sand you move. Which merge should be the
last? If you know the answer for the first seven piles and for the last
seven, you hardly have to look for the answer for all eight.</p>
<p>That is Knuth's optimisation. It speeds up interval
dynamic programs of the form
$$dp[i][j] = \min_{i < k < j} \big( dp[i][k] + dp[k][j] \big) + C(i, j)$$
from $O(n^3)$ to $O(n^2)$. Choosing how to split an interval is the
expensive part, and when the cost $C$ behaves well, the best split of
$[i, j]$ lies between the best splits of $[i, j - 1]$ and $[i + 1, j]$,
so each interval only has to try a few. Knuth found it in 1971 for
<a href="../optimal-bst/index.html">Optimal Binary Search Trees</a>, and
Frances Yao showed in 1980 when it works in general. Merging piles of
stones, optimal alphabetic codes and breaking a string at given points all
fit. It is the interval relative of <a href="../divide-and-conquer-dp/index.html">Divide and Conquer DP Optimisation</a>. I like it because a bound that sounds too good to save
much, one window per cell, adds up to a whole factor of $n$.</p>

<h3 id="merging-piles">Merging Piles</h3>
<p>A row of $n$ piles of stones is merged into one, two neighbouring
piles at a time; each merge costs the size of the new pile. With
boundaries $0, \dots, n$, let $dp[i][j]$ be the cheapest way to merge
piles $i$ to $j - 1$ into one. The last merge joins some $[i, k)$ and
$[k, j)$, and whatever the split, it costs the total size of the
interval, $C(i, j) = s_i + \dots + s_{j-1}$, read from prefix sums. Trying
every $k$ for every interval is $O(n^3)$.</p>
<p>Three piles of $1$, $2$ and $6$ show that the order matters. Merge the
first two for $3$, then everything for $9$: that is $12$. Start with the
last two and it is $8 + 9 = 17$.</p>

<h3 id="the-monotone-split">The Monotone Split</h3>
<p>Let $\text{opt}(i, j)$ be the best $k$ (the smallest, if there are ties).
Yao's theorem: if $C$ satisfies the <em>quadrangle inequality</em>
$$C(a, c) + C(b, d) \le C(a, d) + C(b, c) \quad \text{for } a \le b \le c \le d$$
and is monotone, $C(b, c) \le C(a, d)$, then so does $dp$, and
$$\text{opt}(i, j - 1) \le \text{opt}(i, j) \le \text{opt}(i + 1, j).$$
Range sums satisfy the inequality with equality. So filling the table
by increasing interval length, each cell only tries the splits between
its two neighbours' best splits. Along one diagonal, the windows of
consecutive cells overlap only at their ends, so their sizes add up to
$O(n)$, and the $n$ diagonals cost $O(n^2)$ in all. For $800$ piles the
code tried $1.00\, n^2$ splits, the plain DP $n^3 / 6$.</p>
<img src="img/table.svg" alt="the DP table for merging eight piles, each cell showing the best split and the window of splits searched; along one diagonal, outlined in blue, the windows 2..3, 3..3, 3..5, 5..5, 5..6 overlap only at their ends" style="display: block; width: 70%; margin: 2em auto;"/>
<p>Not every interval DP qualifies. The cost must depend only on the
interval and satisfy both conditions; matrix chain multiplication, whose
cost depends on the split point, does not: on $3000$ random chains of
$3$ to $10$ matrices, restricting the splits to the window gave a wrong
answer $1916$ times. When in doubt, check the inequality, or compare
with the cubic DP on random inputs as the tests here do.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>knuth(n, C) {
  for i: dp[i][i + 1] <- 0; opt[i][i + 1] <- i + 1
  for len in 2 .. n, i in 0 .. n - len {
    j <- i + len
    for k in opt[i][j - 1] .. opt[i + 1][j]:        # the window, not i + 1 .. j - 1
      keep the k minimising dp[i][k] + dp[k][j]
    dp[i][j] <- that minimum + C(i, j); opt[i][j] <- k
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the table for a random row of piles: each step fills one
cell, trying only the splits in its window (red). The last step replays
the merges. The growth chart compares the $O(n^2)$ and $O(n^3)$ DPs.</p>
'''
demo_js = ESC + r'''

const KN_CODE = ['interval [i, j): try k in opt(i, j-1) .. opt(i+1, j)', 'keep the best k; dp = its cost + the interval sum', 'all intervals done: replay the merges from opt'];
let knPlayer = null, knW = [];
function knDraw(f) {
    const n = knW.length, C = Math.min(46, Math.floor(420 / n)), X = j => 30 + (j - 1) * C, Y = i => 20 + i * C;
    let svg = '<svg viewBox="0 0 480 ' + (n * C + 70) + '" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the DP table">';
    for (let i = 0; i < n; i++) for (let j = i + 1; j <= n; j++) {
        const c = f.cells[i + ',' + j], cur = f.cur && f.cur.i === i && f.cur.j === j, inWin = f.cur && f.cur.i === i && f.cur.j === j;
        svg += '<rect x="' + X(j) + '" y="' + Y(i) + '" width="' + C + '" height="' + C + '" fill="' + (cur ? '#dde6ff' : 'none') + '" stroke="' + (cur ? 'blue' : '#999999') + '" stroke-width="' + (cur ? 2 : 0.6) + '"/>';
        if (j === i + 1) svg += '<text x="' + (X(j) + C / 2) + '" y="' + (Y(i) + C / 2 + 4) + '" text-anchor="middle" font-size="' + Math.min(11, C / 3) + '" fill="gray">' + knW[i] + '</text>';
        else if (c) svg += '<text x="' + (X(j) + C / 2) + '" y="' + (Y(i) + C / 2) + '" text-anchor="middle" font-size="' + Math.min(12, C / 3) + '">' + c.cost + '</text><g transform="translate(' + (X(j) + C / 2) + ',' + (Y(i) + C / 2 + Math.min(12, C / 3)) + ') scale(' + Math.min(9, C / 4) / 10 + ')" fill="' + (cur ? 'red' : 'gray') + '">' + /*math 10 inherit end k{=}*/'' + '<text x="1" y="0" font-size="10">' + c.opt + '</text></g>';
    }
    // the row of piles, with the merge being replayed
    const PY = Y(n) + 22;
    knW.forEach((v, i) => svg += '<rect x="' + (30 + i * (420 / n)) + '" y="' + PY + '" width="' + (420 / n - 3) + '" height="18" fill="' + (f.merge && i >= f.merge[0] && i < f.merge[2] ? '#dde6ff' : 'none') + '" stroke="#999999"/><text x="' + (30 + i * (420 / n) + 210 / n) + '" y="' + (PY + 13) + '" text-anchor="middle" font-size="10">' + v + '</text>');
    return svg + '</svg>';
}
function knRun() {
    const n = +document.getElementById('knn').value;
    knW = Array.from({ length: n }, () => 1 + Math.floor(Math.random() * 9));
    const frames = [], cells = {};
    const naive = {}, knuthStats = {}, res = mergeCostKnuth(knW, knuthStats, c => {
        cells[c.i + ',' + c.j] = c;
        frames.push({ line: 0, cur: c, cells: { ...cells }, note: 'piles ' + c.i + '..' + (c.j - 1) + ': try k = ' + c.lo + (c.hi > c.lo ? '..' + c.hi : '') + ' (' + (c.hi - c.lo + 1) + ' of ' + (c.j - c.i - 1) + '); best k = ' + c.opt + ', cost ' + c.cost });
    });
    mergeCostNaive(knW, naive);
    const plan = mergePlan(res.opt, 0, n), S = [0]; knW.forEach(x => S.push(S[S.length - 1] + x));
    plan.forEach(([i, k, j], m) => frames.push({ line: 2, cur: null, cells, merge: [i, k, j], note: 'merge ' + (m + 1) + ': piles ' + i + '..' + (k - 1) + ' with ' + k + '..' + (j - 1) + ', cost ' + (S[j] - S[i]) + (m === plan.length - 1 ? '; total ' + res.cost + ' (the O(n^3) DP agrees: ' + mergeCostNaive(knW) + '); ' + knuthStats.tries + ' splits tried, against ' + naive.tries : '') }));
    if (!knPlayer) knPlayer = new Player(document.getElementById('knplayer'), { code: KN_CODE, frames: [], draw: knDraw });
    knPlayer.load(frames);
    knPlayer.go(1e9);
}
function knGrowth() {
    growthChart(document.getElementById('kngrowth'), { sizes: [100, 200, 400],
        make: n => Array.from({ length: n }, () => 1 + Math.floor(Math.random() * 1000)),
        methods: [{ name: "Knuth's optimisation", run: w => mergeCostKnuth(w).cost, order: n => n * n },
                  { name: 'O(n^3) DP', run: w => mergeCostNaive(w), order: n => n ** 3 }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <label>piles <select id="knn" onchange="knRun()"><option>5</option><option selected>8</option><option>10</option></select></label>
  <button onClick="knRun()">New piles</button>
  <div id="knplayer"></div>
  <div id="kngrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF00264289">Optimum Binary Search Trees</a> - Knuth (1971).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/800141.804691">Efficient Dynamic Programming Using Quadrangle Inequalities</a> - Yao (1980).</li>',
]
page('knuth-optimization/index.html', "Knuth's Optimisation", body, 'cores/knuth-optimization.js', demo_js, demo_html, 'knRun(); knGrowth();', further)
