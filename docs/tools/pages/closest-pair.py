import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>On the screen of a coastguard there are ten thousand ships. Which two are closest to each other? They should get a warning first.</p>
<p>You could measure from every ship to every other. That is fifty million distances, and before you are done all of them have sailed on. And it is nonsense, really. Nobody would measure from a ship off Norway to one off Portugal.</p>
<p>So you want to skip the far ones. But the computer only sees numbers and doesn't know who is far away. The trick is to cut the sea in two halves, again and again.</p>
<p>Games use this for things that bump into each other. Programs that sort pictures use it to find two that are alike.</p>
<p>I like it because of one place where you think it must get slow now, and then it doesn't.</p>

<h3 id="divide">Eight Ships</h3>
<p>Draw a line so that half of the ships are on each side. Then look for the closest pair on the left and the closest pair on the right. On the left C and D are $4.5$ kilometres apart, on the right G and H $3.6$:</p>
<div id="cpfig"><img src="img/strip.svg" alt="eight ships, four on each side of a dashed line; the closest pairs on the left and on the right are joined in blue; around the line is a light blue strip with three ships in it, and an orange line joins the two closest of all, one on each side"/></div>
<p>So the best so far is $3.6$. Is that the answer? Not yet, because a closer pair could have one ship on each side. But then both have to be close to the line. <b>Whoever is more than $3.6$ away from the line can't take part any more.</b> Only three ships are left in the light blue strip, C, D and E.</p>
<p>Go through the strip from bottom to top and compare each ship only with those less than $3.6$ above it:</p>
<table class="steps words">
<thead><tr><th>pair</th><th>how much higher</th><th>distance</th></tr></thead>
<tbody>
<tr><td>D and E</td><td>2</td><td class="result">2.8</td></tr>
<tr><td>D and C</td><td>4</td><td>needn't be measured</td></tr>
<tr><td>E and C</td><td>2</td><td>4.5</td></tr>
</tbody>
</table>
<p>So D and E are the closest, with $2.8$ kilometres. You can move the ships in the picture. Click to add one, and double-click to take one away.</p>
<p>And how do you find the closest pair in each half? In just the same way. Cut it in two again, until only two or three ships are left.</p>

<h3 id="the-strip">And If All Ships Are in the Strip?</h3>
<p>That can happen, if they sail along in a long column. Then the strip is full, and you seem to have gained nothing.</p>
<p>But look closer. On the left no two ships are closer than $3.6$, and on the right neither. We have just made sure of that. So they can't crowd together. How many fit into a square with sides of $3.6$? Cut it into four small ones. If two ships were in the same small one, they would be at most $2.5$ apart, and that can't be. So there are four at most.</p>
<p>Above a ship you only look as high as $3.6$. That is one square on the left and one on the right, so eight ships at most, and one of them is the ship itself. <b>Each ship has to be compared with seven others at most, no matter how many there are.</b></p>

<h3 id="how-much-it-saves">How Much It Saves</h3>
<p>Here is what my computer needed for random points:</p>
<table class="steps">
<thead><tr><th>points</th><th>how</th><th>seconds</th></tr></thead>
<tbody>
<tr><td>20,000</td><td>all pairs</td><td>0.57</td></tr>
<tr><td>200,000</td><td>cut in half</td><td class="result">0.19</td></tr>
</tbody>
</table>
<p>Ten times as many points in a third of the time. For each point only about one distance was measured on average.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on whether you ask once or all the time:</p>
<ul>
<li><b>Once, for all points together.</b> Take this.</li>
<li><b>For one place after the other, who is nearest here?</b> See <a href="../kd-tree/index.html">the tree of boxes</a>.</li>
<li><b>For every point its nearest neighbour.</b> See <a href="../delaunay/index.html">the net of triangles</a>. The nearest one is always joined to it.</li>
<li><b>Everything moves all the time, as in a game.</b> Then put a grid over it and only look in the squares next door.</li>
<li><b>Fewer than a hundred points.</b> Measure all pairs. That is three lines.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't sort the strip each time.</b> Let each half hand back its ships in order from bottom to top, and put the two lists together like two packs of cards. That is quicker.</p>
<p><b>Ships right on the line.</b> If several have the same place from left to right, count off the first half and don't go by the line. Otherwise one side can stay empty.</p>
<p><b>Two in the same place.</b> Then the distance is $0$, and the strip has no width. That is right. Nobody can be closer.</p>
<p><b>Round numbers late.</b> Compare the squares of the distances. Then you save the root, and nothing gets rounded.</p>
<p>Michael Shamos and Dan Hoey published it in 1975. It is in nearly every textbook, because the seven is such a nice surprise.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>closest(ships) {        # sorted from left to right
  if there are 2 or 3: measure all pairs
  cut them into a left and a right half
  d <- the smaller of closest(left), closest(right)
  put both halves together, sorted from bottom to top
  strip <- all less than d away from the line
  for each ship p in the strip, from the bottom up
    for each ship q above it, less than d higher
      d <- min(d, distance(p, q))
  return d
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Scatter some points and find the two that are closest. The page also measures all pairs and compares. With $20{,}000$ points you notice the difference. The chart at the bottom shows how it goes on.</p>
'''
demo_js = ESC + r'''

function cpGrowth() {
    growthChart(document.getElementById('cpgrowth'), { sizes: [1000, 10000, 100000],
        make: n => Array.from({ length: n }, () => [Math.random(), Math.random()]),
        methods: [{ name: 'cut in half', run: P => closestPair(P).distance, order: n => n * Math.log2(n) },
                  { name: 'all pairs', run: P => { let b = Infinity; for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) { const d = Math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1]); if (d < b) b = d; } return b; }, order: n => n * n }],
        same: (a, b) => a === b });
}

const cpFigP = [[1, 7], [3, 2], [6, 6], [8, 2], [10, 4], [13, 8], [15, 3], [17, 6]].map(([x, y]) => [10 + 28 * x, 296 - 28 * y]);
function cpFigDraw() {
    const P = cpFigP, host = document.getElementById('cpfig'), W = 520, H = 340;
    let svg = '<svg class="fig" viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="display: block; margin: 2em auto 0.5em; max-width: 100%; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg" aria-label="ships on both sides of a dashed line, with the strip around it">', note = 'Add a few ships. There have to be at least four.';
    const seg = (pr, col, w) => pr ? '<line x1="' + P[pr[0]][0] + '" y1="' + P[pr[0]][1] + '" x2="' + P[pr[1]][0] + '" y2="' + P[pr[1]][1] + '" stroke="' + col + '" stroke-width="' + w + '"/>' : '';
    let s = null;
    if (P.length >= 4) {
        s = closestSplit(P);
        const d = isFinite(s.d) ? s.d : 0;
        svg += '<rect x="' + (s.midX - d) + '" y="0" width="' + 2 * d + '" height="' + H + '" fill="#eef2ff"/>';
        svg += '<line x1="' + s.midX + '" y1="0" x2="' + s.midX + '" y2="' + H + '" stroke="#999999" stroke-dasharray="5,2"/>';
        svg += seg(s.left.pair, 'blue', 1.5) + seg(s.right.pair, 'blue', 1.5) + seg(s.cross, 'darkorange', 3);
        if (s.cross) for (const i of s.cross) svg += '<circle cx="' + P[i][0] + '" cy="' + P[i][1] + '" r="11" fill="none" stroke="darkorange" stroke-width="1.8"/>';
        note = 'Closest on the left ' + (s.left.distance / 28).toFixed(1) + ', on the right ' + (s.right.distance / 28).toFixed(1) + '. In the strip ' + (s.strip.length === 1 ? 'is 1' : 'are ' + s.strip.length) + ' of ' + P.length + ' ships. ' +
            (s.cross ? 'A pair across the line is closer, with ' + (s.distance / 28).toFixed(1) + '.' : 'No pair across the line is closer.');
    }
    const strip = new Set(s ? s.strip : []);
    P.forEach(([x, y], i) => svg += '<circle data-i="' + i + '" cx="' + x + '" cy="' + y + '" r="6" fill="' + (strip.has(i) ? 'blue' : 'black') + '" stroke="black" stroke-width="1" style="cursor: grab;"/>');
    host.innerHTML = svg + '</svg><p class="player-note" style="text-align: center;">' + note + '</p>';
}
function cpFigInit() {
    cpFigDraw();
    editable(document.getElementById('cpfig'), { points: cpFigP, add: true, remove: true, onChange: cpFigDraw });
}

function cpRun() {
    const n = Math.max(2, Math.min(300000, parseInt(document.getElementById('cpn').value, 10) || 500));
    const P = Array.from({ length: n }, () => [Math.random(), Math.random()]);
    const st = { distances: 0 }, t = performance.now(), r = closestPair(P, st), ms = performance.now() - t;
    let brute = '';
    if (n <= 20000) { const t2 = performance.now(); let b = Infinity; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) { const d = Math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1]); if (d < b) b = d; } brute = ' All pairs are ' + (n * (n - 1) / 2).toLocaleString('en-US') + ' distances and took ' + (performance.now() - t2).toFixed(1) + '. ' + (b === r.distance ? 'The answer is the same.' : 'The answer is different!'); }
    let svg = '';
    if (n <= 3000) {
        const S = 380, X = p => 10 + p[0] * (S - 20), Y = p => 10 + p[1] * (S - 20);
        svg = '<svg viewBox="0 0 ' + S + ' ' + S + '" width="' + S + '" style="max-width: 100%; border: 1px solid #ccc;" xmlns="http://www.w3.org/2000/svg">';
        P.forEach(p => svg += '<circle cx="' + X(p) + '" cy="' + Y(p) + '" r="' + (n > 500 ? 1.2 : 2.5) + '" fill="black"/>');
        const [a, b] = r.pair; svg += '<circle cx="' + X(P[a]) + '" cy="' + Y(P[a]) + '" r="8" fill="none" stroke="darkorange" stroke-width="2"/><circle cx="' + X(P[b]) + '" cy="' + Y(P[b]) + '" r="8" fill="none" stroke="darkorange" stroke-width="2"/></svg>';
    }
    document.getElementById('cpout').innerHTML = svg + '<p>' + n.toLocaleString('en-US') + ' points. The two closest are found after measuring ' + st.distances.toLocaleString('en-US') + ' distances, in ' + ms.toFixed(1) + ' thousandths of a second.' + brute + '</p>';
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<script src="../livefig.js"></script>
<div id="demo">
  <label>points <input type="number" id="cpn" value="500" min="2" max="300000" style="width: 7em;" /></label>
  <button onClick="cpRun()">Scatter points</button>
  <div id="cpout"></div>
  <p>Both ways with more and more random points, measured in your browser:</p>
  <div id="cpgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1975.8">Closest-Point Problems</a> - Shamos and Hoey (1975), the divide-and-conquer algorithm.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/800113.803652">Divide-and-Conquer in Multidimensional Space</a> - Bentley and Shamos (1976), the extension to higher dimensions.</li>',
]
page('closest-pair/index.html', 'Closest Pair of Points', body, 'cores/closest-pair.js', demo_js, demo_html, 'cpRun(); cpFigInit(); cpGrowth();', further)
