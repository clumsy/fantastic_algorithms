import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Eight houses stand along a road, and there will be two or three post boxes. Where do you put them, so that nobody has to walk too far?</p>
<p>With eight houses you see it at once. With ten thousand houses and fifty boxes you don't, and there are more possibilities than atoms in the universe.</p>
<p>There is a sure way to find the best one. It works its way along the road, and each time it asks where the last box begins to be in charge. But it asks far too often. A single remark makes it a hundred times faster. <b>If you add a house at the end, the last box never moves to the left.</b></p>
<p>The same question comes up when a novel is bound in ten volumes, when work is shared out among machines, or when a map has only five colours for all incomes.</p>
<p>I like it because you begin in the middle, and the middle tells everybody else where not to look.</p>

<h3 id="k-means-on-a-line">Eight Houses</h3>
<p>The houses stand at kilometre $1, 2, 3, 7, 8, 13, 14$ and $15$. Each box serves a few houses next to each other, and it stands at their average. For each house you count the square of its way. Then one long way is worse than several short ones.</p>
<p>Begin small. Take only the first five houses and two boxes. Where does the second box take over?</p>
<table class="steps">
<thead><tr><th>second box from</th><th>first box</th><th>second box</th><th>together</th></tr></thead>
<tbody>
<tr><td>house 2</td><td>0</td><td>26</td><td>26</td></tr>
<tr><td>house 3</td><td>0.5</td><td>14</td><td>14.5</td></tr>
<tr><td>house 4</td><td>2</td><td>0.5</td><td class="result">2.5</td></tr>
<tr><td>house 5</td><td>20.8</td><td>0</td><td>20.8</td></tr>
</tbody>
</table>
<p>So the first box is for the houses at $1$, $2$ and $3$, and the second for those at $7$ and $8$. Do this for the first two houses, for the first three and so on up to all eight. Then you have a table for two boxes.</p>
<p>And three boxes? Try where the <em>third</em> one takes over. What comes before it is served by two boxes, and for that you only look into the table. In this way you get from two to three, from three to four, and as far as you like.</p>

<h3 id="monotone-splits">Where Not to Look</h3>
<p>Look at where the second box takes over, for the first two houses up to all eight. It is house $2, 2, 4, 4, 4, 4, 6$. The numbers never go down. That makes sense. A new house at the right end pulls the last box to the right, never to the left.</p>
<p>So don't go from left to right. <b>Begin in the middle.</b> For five houses you have tried everything, and the answer was house $4$. Now you know that for fewer houses it is at most house $4$, and for more houses at least house $4$. Then do the middle of each half, and so on:</p>
<table class="steps">
<thead><tr><th>houses</th><th>you try</th><th>best</th></tr></thead>
<tbody>
<tr><td>5</td><td>2, 3, 4, 5</td><td class="result">4</td></tr>
<tr><td>3</td><td>2, 3</td><td class="result">2</td></tr>
<tr><td>7</td><td>4, 5, 6, 7</td><td class="result">4</td></tr>
<tr><td>4</td><td>2, 3, 4</td><td class="result">4</td></tr>
<tr><td>6</td><td>only 4</td><td class="result">4</td></tr>
<tr><td>8</td><td>4, 5, 6, 7, 8</td><td class="result">6</td></tr>
</tbody>
</table>
<p>For six houses there is only one place left to try. It lies between five and seven, and both have the answer $4$.</p>
<p>With eight houses you don't save much. With forty you see it in this picture. The red dots are the answers, and they climb like a staircase. The blue lines are all the places that were tried. The grey triangle is what you would have tried otherwise:</p>
<img src="img/opt.svg" alt="a staircase of red dots rising to the right inside a large grey triangle; short blue lines near the dots show the places that were tried"/>
<p>With ten thousand houses it is about a hundred thousand tries for each box, instead of fifty million.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>Whenever something in a row is divided into a fixed number of pieces:</p>
<ul>
<li><b>A map with five colours.</b> Which incomes get the same colour? The borders should lie where there are gaps.</li>
<li><b>A picture with sixteen shades of grey.</b> Which ones, so that you see the difference least?</li>
<li><b>Volumes of a novel.</b> Each should be about as thick as the others, and no chapter is torn apart.</li>
<li><b>Work for ten machines.</b> The parts have a fixed order, and all machines should be done at about the same time.</li>
</ul>

<h3 id="relatives">Which One to Take</h3>
<p>Dividing something up is a large family. Ask what exactly you want:</p>
<ul>
<li><b>A fixed number of pieces, and the sum should be small.</b> Take this.</li>
<li><b>Only the worst piece counts.</b> Then guess how bad it may be, and <a href="../binary-search/index.html">halve the range</a>. That is much simpler.</li>
<li><b>The number of pieces is free, and each one costs something.</b> See the <a href="../convex-hull-trick/index.html">frog on the stones</a>.</li>
<li><b>Points in a plane and not on a line.</b> Then nobody knows a fast way that is always right. See <a href="../k-means/index.html">the two fire stations</a>.</li>
<li><b>You join neighbouring pieces again and again.</b> There is a similar trick for that, by <a href="../knuth-optimization/index.html">Donald Knuth</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Does it really never go back?</b> Everything depends on this. For boxes on a road it is true. For other costs it may be wrong, and then you get a wrong answer without any warning. Test it with the slow way on a few hundred small examples.</p>
<p><b>The cost of a piece must be quick to find.</b> If you add up all houses of a piece each time, the time you saved is gone. Prepare <a href="../prefix-sums/index.html">sums from the beginning</a>, one of the places and one of their squares. Then each piece takes one step.</p>
<p><b>Sort first.</b> The houses must be in order along the road.</p>
<p><b>More boxes than houses.</b> Then some would have nothing to do. Stop when each house has its own.</p>
<p>In books "never goes back" is called monotone, and there is a condition that guarantees it, the quadrangle inequality. The program for points on a line is known as Ckmeans.1d.dp. Haizhou Wang and Mingzhou Song published it in 2011.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># best[i]: the first i houses with one box less
next_box(best) {
  solve(lo, hi, from, to) {
    if lo > hi: return
    mid <- the middle of lo and hi
    for j in from .. min(to, mid):   # box takes over
      new[mid] <- the smallest of
          best[j] + cost(houses j + 1 to mid)
      at[mid] <- the j where it was smallest
    solve(lo, mid - 1, from, at[mid])
    solve(mid + 1, hi, at[mid], to)
  }
  solve(0, n, 0, n)
  return new
}

best <- cost(houses 1 to i) for each i
repeat boxes - 1 times: best <- next_box(best)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Forty houses on a road, coloured by the box they belong to. Go through the last box step by step. The red frame shows which houses are still open and which places are left to try. How quickly does it get narrow?</p>
'''
demo_js = ESC + r'''

const DC_CODE = ['all boxes but the last are done', 'take the middle, and try every place in the frame', 'fewer houses: only up to there, more houses: only from there', 'done, and the last entry is the answer'];
const DC_COLORS = ['blue', 'red', 'green', 'darkorange', 'purple', 'teal', 'brown', 'gray'];
let dcPlayer = null, dcX = [], dcK = 3, dcRes = null;
function dcDraw(f) {
    const x = dcX, n = x.length, W = 480;
    const lo = x[0], hi = x[n - 1], X = v => 20 + (v - lo) / (hi - lo || 1) * (W - 40);
    let svg = '<svg viewBox="0 0 ' + W + ' 60" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the houses, coloured by their box">';
    svg += '<line x1="10" y1="30" x2="' + (W - 10) + '" y2="30" stroke="#999999"/>';
    const g = dcRes.groups;
    x.forEach((v, i) => { let c = 0; while (c + 1 < g.length && g[c + 1] <= i) c++; svg += '<circle cx="' + X(v).toFixed(1) + '" cy="30" r="4" fill="' + (f.final ? DC_COLORS[c % 8] : '#999999') + '" fill-opacity="0.7"/>'; });
    svg += '</svg>';
    // the opt(i) grid of the last layer
    const C = Math.min(9, Math.floor(400 / (n + 1))), L = 30, T = 10, px = i => L + i * C, py = j => T + (n - j) * C;
    let grid = '<svg viewBox="0 0 ' + (L + (n + 1) * C + 10) + ' ' + (T + (n + 1) * C + 20) + '" width="' + (L + (n + 1) * C + 10) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="where the last box takes over, and what was tried">';
    grid += '<path d="M' + px(0) + ',' + py(0) + ' L' + px(n) + ',' + py(0) + ' L' + px(n) + ',' + py(n) + ' Z" fill="#999999" fill-opacity="0.15" stroke="#999999" stroke-dasharray="5,2"/>';
    f.calls.forEach(c => grid += '<line x1="' + px(c.mid) + '" y1="' + py(c.optLo) + '" x2="' + px(c.mid) + '" y2="' + py(c.optHi) + '" stroke="blue" stroke-width="1.2" stroke-opacity="0.5"/>');
    if (f.cur) {
        const c = f.cur;
        grid += '<rect x="' + (px(c.lo) - C / 2) + '" y="' + (py(c.optHi) - C / 2) + '" width="' + (c.hi - c.lo + 1) * C + '" height="' + (c.optHi - c.optLo + 1) * C + '" fill="none" stroke="red" stroke-width="1.5"/>';
        grid += '<line x1="' + px(c.mid) + '" y1="' + py(c.optLo) + '" x2="' + px(c.mid) + '" y2="' + py(c.optHi) + '" stroke="blue" stroke-width="2.5"/>';
    }
    f.calls.concat(f.cur ? [f.cur] : []).forEach(c => grid += '<circle cx="' + px(c.mid) + '" cy="' + py(c.opt) + '" r="' + Math.max(2, C / 3) + '" fill="red"/>');
    grid += '<g transform="translate(' + px(n / 2) + ',' + (T + (n + 1) * C + 14) + ')">' + '' + '</g>';
    return svg + grid + '</svg>';
}
function dcRun() {
    dcK = +document.getElementById('dck').value;
    const frames = [], calls = [];
    let scanned = 0;
    dcRes = kmeansDC(dcX, dcK, c => { if (c.g !== dcK) return; scanned += c.optHi - c.optLo + 1; frames.push({ line: 1, cur: c, calls: calls.slice(), note: 'from ' + c.lo + ' to ' + c.hi + ' houses are open; for ' + c.mid + ' try places ' + c.optLo + ' to ' + c.optHi + '; the best is ' + c.opt + ', so fewer houses look only up to ' + c.opt + ' and more only from ' + c.opt }); calls.push(c); });
    const n = dcX.length;
    frames.unshift({ line: 0, cur: null, calls: [], note: n + ' houses and ' + dcK + ' boxes; ' + (dcK === 2 ? 'the first one is' : 'the first ' + (dcK - 1) + ' are') + ' done, now the last one' });
    const q = kmeansQuadratic(dcX, dcK);
    frames.push({ line: 3, cur: null, calls, final: true, note: 'the best is ' + dcRes.cost.toFixed(1) + (Math.abs(dcRes.cost - q.cost) < 1e-6 * Math.max(1, q.cost) ? ', and trying everything gives the same' : ', but trying everything gives ' + q.cost.toFixed(1) + ' (!)') + '; for the last box ' + scanned + ' places were tried instead of ' + (n + 1) * (n + 2) / 2 });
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
        methods: [{ name: 'from the middle', run: x => kmeansDC(x, 8).cost, order: n => n * Math.log2(n) },
                  { name: 'trying everything', run: x => kmeansQuadratic(x, 8).cost, order: n => n * n }],
        same: (a, b) => Math.abs(a - b) <= 1e-6 * Math.max(1, Math.abs(b)) });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <label>boxes <select id="dck" onchange="dcRun()"><option>2</option><option selected>3</option><option>4</option><option>6</option></select></label>
  <button onClick="dcRandom()">Another road</button>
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
