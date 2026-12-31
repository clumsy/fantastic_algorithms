import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Some piles of sand lie in a row. You want to make one large pile of them. Each time you may only put two neighbours together, and that costs as much as the sand you have to move. In which order is it cheapest?</p>
<p>With four piles you can try everything. With a thousand you need a table, and even then a computer has a lot to do. It has to look at every stretch of the row, and in every stretch at every place where it could be cut.</p>
<p>But there is a shortcut. If you know the best place to cut for two slightly shorter stretches, the best place for the long one lies between them. Often there is only one left to try.</p>
<p>The same question comes up when a long beam is to be sawn at given places, or when a <a href="../optimal-bst/index.html">dictionary</a> should be quick for the words that are looked up most.</p>
<p>I like it because one short sentence, "look between the neighbours", makes the work a hundred times less.</p>

<h3 id="merging-piles">Four Piles</h3>
<p>The piles weigh 3, 4, 5 and 2. There are five ways to put them together:</p>
<table class="steps words">
<thead><tr><th>order</th><th>what you move</th><th>in all</th></tr></thead>
<tbody>
<tr><td>(3 4) and (5 2), then both</td><td>7 + 7 + 14</td><td class="result">28</td></tr>
<tr><td>3 with (4 (5 2))</td><td>7 + 11 + 14</td><td>32</td></tr>
<tr><td>((3 4) 5) with 2</td><td>7 + 12 + 14</td><td>33</td></tr>
<tr><td>3 with ((4 5) 2)</td><td>9 + 11 + 14</td><td>34</td></tr>
<tr><td>(3 (4 5)) with 2</td><td>9 + 12 + 14</td><td>35</td></tr>
</tbody>
</table>
<p>The last step always costs 14, because then everything is moved. So the only question is <b>where the last step cuts the row</b>. After the first pile, after the second or after the third? The two parts are again short rows, and for them you ask the same.</p>

<h3 id="the-table">Short Rows First</h3>
<p>So begin with the shortest rows and write down for each of them what it costs, and where to cut it:</p>
<table class="steps words">
<thead><tr><th>piles</th><th>cuts</th><th>cheapest</th><th>best cut</th></tr></thead>
<tbody>
<tr><td>3 4</td><td></td><td>7</td><td>after pile 1</td></tr>
<tr><td>4 5</td><td></td><td>9</td><td>after pile 2</td></tr>
<tr><td>5 2</td><td></td><td>7</td><td>after pile 3</td></tr>
<tr><td>3 4 5</td><td>9 + 12 or 7 + 12</td><td>19</td><td class="result">after pile 2</td></tr>
<tr><td>4 5 2</td><td>7 + 11 or 9 + 11</td><td>18</td><td class="result">after pile 2</td></tr>
<tr><td>3 4 5 2</td><td>only 7 + 7 + 14</td><td>28</td><td>after pile 2</td></tr>
</tbody>
</table>
<p>Look at the last line. For the first three piles the best cut was after pile 2, and for the last three as well. <b>Then for all four it can't be anywhere else.</b> You needn't try the other two at all.</p>
<p>If the first three had said "after pile 1" and the last three "after pile 3", all of them would have been left. But that rarely happens.</p>

<h3 id="the-monotone-split">Why Between the Neighbours?</h3>
<p>Imagine a row whose best cut you know. Now a new pile is added on the right. The right part gets heavier, so perhaps the cut moves to the right to share it out better. But it never moves to the left. If you add one on the left, it is the other way round.</p>
<p>So the answer for the shorter row without the last pile is the lower limit, and the one without the first pile is the upper limit.</p>
<p>How much does it save? Look at all rows with four of eight piles. In each square there is the best cut, and below it are the ones that had to be tried:</p>
<img src="img/table.svg" alt="a triangle of squares for eight piles; each square belongs to a stretch and shows its best cut with the cuts that were tried below; along the blue diagonal they are 2 to 3, 3, 3 to 5, 5 and 5 to 6"/>
<p>Along the blue diagonal it goes 2 to 3, 3, 3 to 5, 5, and 5 to 6. Where one stops, the next one begins. So together they walk only once along the row. For a thousand piles that makes about a million tries. Without the shortcut it would be more than a hundred million.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what a step costs and how it is cut:</p>
<ul>
<li><b>Two parts are put together, and the step costs the whole row.</b> Take this. Sand, beams and dictionaries are of this kind.</li>
<li><b>Up to a few hundred piles.</b> Then you can try all cuts too. A simple program is quick enough.</li>
<li><b>You may put any two piles together, not only neighbours.</b> Then it is much easier. Always take the two lightest, as with <a href="../huffman-coding/index.html">short codes for frequent letters</a>.</li>
<li><b>A long row should be cut into a fixed number of parts.</b> See <a href="../divide-and-conquer-dp/index.html">the best places for a few cuts</a>.</li>
<li><b>Multiplying a chain of matrices.</b> Don't take it. There a step costs more or less depending on where you cut, and the shortcut often gives something wrong.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Test it.</b> The shortcut isn't always allowed, and you get no warning. Write the slow program too, and let both run on small random rows.</p>
<p><b>The step has to cost the same wherever you cut.</b> And a longer row must never be cheaper than a piece of it.</p>
<p><b>If two cuts are equally good, always take the same one,</b> for example the first. Otherwise the limits may get mixed up.</p>
<p><b>Go by length.</b> All rows with three piles have to be done before you begin with four. Otherwise the neighbours don't know their answer yet.</p>
<p>Donald Knuth found it in 1971 for dictionaries. In 1980 Frances Yao showed when it works in general. In books the condition is called the quadrangle inequality.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>cheapest(piles 1 .. n) {
  for each pile i: cost[i][i] <- 0, cut[i][i] <- i
  for length in 2 .. n {
    for each row i .. j of this length {
      from <- cut[i][j - 1]    # without the last pile
      to <- cut[i + 1][j]          # without the first
      for k in from .. to, but below j
        try cost[i][k] + cost[k + 1][j], keep the best
      cost[i][j] <- the best + weight of piles i .. j
      cut[i][j] <- the k that gave it
    }
  }
  return cost[1][n]
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the four piles. Step through the table. In each square you see what the row costs, and below it after which pile it is cut. At the end the piles are put together. Then take ten new piles. How many tries are saved?</p>
'''
demo_js = ESC + r'''

const KN_CODE = ['only try the cuts between those of the two neighbours', 'take the best one and add the weight of the row', 'the table is full: put the piles together'];
let knPlayer = null, knW = [];
function knDraw(f) {
    const n = knW.length, C = Math.min(46, Math.floor(420 / n)), X = j => 30 + (j - 1) * C, Y = i => 20 + i * C;
    let svg = '<svg viewBox="0 0 480 ' + (n * C + 70) + '" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the table of all rows, and the piles below it">';
    for (let i = 0; i < n; i++) for (let j = i + 1; j <= n; j++) {
        const c = f.cells[i + ',' + j], cur = f.cur && f.cur.i === i && f.cur.j === j, inWin = f.cur && f.cur.i === i && f.cur.j === j;
        svg += '<rect x="' + X(j) + '" y="' + Y(i) + '" width="' + C + '" height="' + C + '" fill="' + (cur ? '#dde6ff' : 'none') + '" stroke="' + (cur ? 'blue' : '#999999') + '" stroke-width="' + (cur ? 2 : 0.6) + '"/>';
        if (j === i + 1) svg += '<text x="' + (X(j) + C / 2) + '" y="' + (Y(i) + C / 2 + 4) + '" text-anchor="middle" font-size="' + Math.min(11, C / 3) + '" fill="gray">' + knW[i] + '</text>';
        else if (c) svg += '<text x="' + (X(j) + C / 2) + '" y="' + (Y(i) + C / 2) + '" text-anchor="middle" font-size="' + Math.min(12, C / 3) + '">' + c.cost + '</text><g transform="translate(' + (X(j) + C / 2) + ',' + (Y(i) + C / 2 + Math.min(12, C / 3)) + ') scale(' + Math.min(9, C / 4) / 10 + ')" fill="' + (cur ? 'darkorange' : 'gray') + '"><text x="0" y="0" text-anchor="middle" font-size="10">after ' + c.opt + '</text></g>';
    }
    // the row of piles, with the merge being replayed
    const PY = Y(n) + 22;
    knW.forEach((v, i) => svg += '<rect x="' + (30 + i * (420 / n)) + '" y="' + PY + '" width="' + (420 / n - 3) + '" height="18" fill="' + (f.merge && i >= f.merge[0] && i < f.merge[2] ? '#dde6ff' : 'none') + '" stroke="#999999"/><text x="' + (30 + i * (420 / n) + 210 / n) + '" y="' + (PY + 13) + '" text-anchor="middle" font-size="10">' + v + '</text>');
    return svg + '</svg>';
}
function knRun(fresh = false) {
    const n = +document.getElementById('knn').value;
    knW = n === 4 && !fresh ? [3, 4, 5, 2] : Array.from({ length: n }, () => 1 + Math.floor(Math.random() * 9));
    const frames = [], cells = {};
    const naive = {}, knuthStats = {}, res = mergeCostKnuth(knW, knuthStats, c => {
        cells[c.i + ',' + c.j] = c;
        frames.push({ line: 0, cur: c, cells: { ...cells }, note: 'Piles ' + (c.i + 1) + ' to ' + c.j + ': ' + (c.hi > c.lo ? 'try the cuts after ' + c.lo + ' to ' + c.hi + '. The best is after ' + c.opt : 'only the cut after ' + c.opt + ' is left') + '. That costs ' + c.cost + '.' });
    });
    mergeCostNaive(knW, naive);
    const plan = mergePlan(res.opt, 0, n), S = [0]; knW.forEach(x => S.push(S[S.length - 1] + x));
    plan.forEach(([i, k, j], m) => frames.push({ line: 2, cur: null, cells, merge: [i, k, j], note: 'Put together ' + (k - i === 1 ? 'pile ' + k : 'piles ' + (i + 1) + ' to ' + k) + ' and ' + (j - k === 1 ? 'pile ' + j : 'piles ' + (k + 1) + ' to ' + j) + ' for ' + (S[j] - S[i]) + '.' + (m === plan.length - 1 ? ' In all it costs ' + res.cost + '. That took ' + knuthStats.tries + ' tries, and without the shortcut ' + naive.tries + '.' : '') }));
    if (!knPlayer) knPlayer = new Player(document.getElementById('knplayer'), { code: KN_CODE, frames: [], draw: knDraw });
    knPlayer.load(frames);
    knPlayer.go(1e9);
}
function knGrowth() {
    growthChart(document.getElementById('kngrowth'), { sizes: [100, 200, 400],
        make: n => Array.from({ length: n }, () => 1 + Math.floor(Math.random() * 1000)),
        methods: [{ name: 'between the neighbours', run: w => mergeCostKnuth(w).cost, order: n => n * n },
                  { name: 'try every cut', run: w => mergeCostNaive(w), order: n => n ** 3 }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <label>piles <select id="knn" onchange="knRun()"><option selected>4</option><option>8</option><option>10</option></select></label>
  <button onClick="knRun(true)">New piles</button>
  <div id="knplayer"></div>
  <div id="kngrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF00264289">Optimum Binary Search Trees</a> - Knuth (1971).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/800141.804691">Efficient Dynamic Programming Using Quadrangle Inequalities</a> - Yao (1980).</li>',
]
page('knuth-optimization/index.html', "Knuth's Optimisation", body, 'cores/knuth-optimization.js', demo_js, demo_html, 'knRun(); knGrowth();', further)
