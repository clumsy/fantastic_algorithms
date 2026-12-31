import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to plant trees in a meadow, and it should look like a real wood. If you put them in rows, it looks like a plantation. If you throw stones at random and plant a tree where each one lands, some of them stand on top of each other, and somewhere else nothing grows at all.</p>
<p>In a real wood the trees keep their distance, and yet there is no order in it. So the rule is, at random, but <b>never two of them closer than three metres</b>. And there should be no room left for another one.</p>
<p>Games do that for grass and stones. Printers do it for tiny dots of ink, so that grey looks even. The cells in our eyes stand like this too.</p>
<p>I like it because the wood grows by itself, from tree to tree.</p>

<h3 id="the-first-trees">The First Trees</h3>
<p>Plant the first one anywhere, say at (5, 5). For the next one don't look all over the meadow but near this tree, where there is still room. It must be at least 3 metres away, and more than 6 would leave too large a gap. So choose a place at random between 3 and 6 metres from it, and measure the distance to all trees so far:</p>
<table class="steps words">
<thead><tr><th>place</th><th>distance to the trees</th><th></th></tr></thead>
<tbody>
<tr><td>(5, 5)</td><td></td><td class="result">tree 1</td></tr>
<tr><td>(8, 6)</td><td>3.2</td><td class="result">tree 2</td></tr>
<tr><td>(7, 8)</td><td>3.6 and 2.2</td><td>too close to tree 2</td></tr>
<tr><td>(4, 9)</td><td>4.1 and 5.0</td><td class="result">tree 3</td></tr>
<tr><td>(2, 4)</td><td>3.2, 6.3 and 5.4</td><td class="result">tree 4</td></tr>
</tbody>
</table>
<p>It goes on like this. If thirty tries around a tree have failed, there is probably no room near it any more. Then you are done with this tree and go on with another. When you are done with all of them, the meadow is full.</p>

<h3 id="clumps-and-holes">What Is the Difference?</h3>
<p>On the left the trees have been planted wherever a stone fell. On the right there are just as many with this rule:</p>
<img src="img/compare.svg" alt="two squares with equally many points; on the left some lie on top of each other and there are large holes; on the right they are spread at random but none is close to another"/>
<p>On the left you see groups and holes, although nobody has made them on purpose. That is what pure chance looks like. On the right you can't see any pattern either. But there are no two close together, and no large hole.</p>

<h3 id="growing-from-active-points">Without Measuring to Every Tree</h3>
<p>With a thousand trees you would have to measure a thousand distances for each new place. But only the ones close by matter.</p>
<p>So lay a net over the meadow, with squares just so small that <b>only one tree has room in each</b>. For three metres the squares have to be about 2.1 metres wide, because then the diagonal is exactly 3. In each square write down which tree stands there.</p>
<p>For a new place look only at its own square and at the two rings of squares around it. That is 25 squares, and most of them are empty. All the others are too far away anyway. So it doesn't matter whether there are a hundred trees or a million. Each new one takes the same time.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you want it for:</p>
<ul>
<li><b>At random, but never too close, and without holes.</b> Take this.</li>
<li><b>You have to stop at any time, and it should be even up to then.</b> Then <a href="../low-discrepancy/index.html">count and read the number backwards</a>. That looks more regular.</li>
<li><b>A given number of points, neither more nor less.</b> Then put one point into each square of a grid, at random within the square. It isn't quite as even, but easy.</li>
<li><b>Really independent points,</b> for example for a statistic. Then don't take this. Here each tree knows where the others are.</li>
<li><b>Denser in some places than in others.</b> Let the distance depend on the place. Then the squares of the net have to fit the smallest distance.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Now and then a small gap is left.</b> Thirty tries may all miss it. If you want it fuller, try more often.</p>
<p><b>You don't know beforehand how many trees there will be.</b> For a distance of 3 metres it is about one for every 14 square metres.</p>
<p><b>Stay inside the meadow.</b> A place beyond the fence doesn't count, even if it is far enough from all trees.</p>
<p><b>The picture shall repeat, as with a wallpaper?</b> Then measure across the edge as well, as if the right side were joined to the left.</p>
<p>Robert Bridson described it in 2007 on a single page. In books it is called Poisson disk sampling.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>plant(meadow, r) {
  plant the first tree anywhere
  open <- this tree            # may have room near it
  while there is a tree t in open {
    try up to 30 times {
      p <- a place at random, r to 2r away from t
      if p is in the meadow and no tree in the
          25 squares around p is closer than r {
        plant a tree at p, add it to open
        stop trying
      }
    }
    if all 30 have failed: take t out of open
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Watch the wood grow. Around the tree whose turn it is you see two circles, and between them a new place is looked for. Orange trees may still have room near them, and black ones are done. How many trees fit in if the distance is half as large? Below, throwing stones all over the meadow races against this way.</p>
'''
demo_js = ESC + r'''

const PD_CODE = ['take a tree that may still have room near it', 'try up to 30 places between the two circles', 'one is far enough from all: plant a tree', 'all 30 failed: this tree is done', 'all trees are done: the meadow is full'];
let pdPlayer = null, pdW = 440, pdH = 260, pdR = 24;
function pdDraw(f) {
    let svg = '<svg viewBox="0 0 ' + (pdW + 20) + ' ' + (pdH + 20) + '" width="' + (pdW + 20) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the meadow so far">';
    svg += '<rect x="10" y="10" width="' + pdW + '" height="' + pdH + '" fill="none" stroke="#999999"/>';
    if (f.ring) { const [x, y] = f.pts[f.ring]; svg += '<circle cx="' + (10 + x) + '" cy="' + (10 + y) + '" r="' + pdR + '" fill="none" stroke="blue" stroke-dasharray="4,3"/><circle cx="' + (10 + x) + '" cy="' + (10 + y) + '" r="' + 2 * pdR + '" fill="none" stroke="blue" stroke-dasharray="4,3"/>'; }
    for (let i = 0; i < f.n; i++) { const [x, y] = f.pts[i]; svg += '<circle cx="' + (10 + x).toFixed(1) + '" cy="' + (10 + y).toFixed(1) + '" r="' + (i === f.last ? 5 : 3.5) + '" fill="' + (f.active.has(i) ? 'darkorange' : 'black') + '"/>'; }
    return svg + '</svg>';
}
function pdRun() {
    pdR = +document.getElementById('pdr').value;
    const frames = [], active = new Set([0]);
    const steps = [];
    const res = poissonDisk(pdW, pdH, pdR, 30, Math.random, s => steps.push(s));
    const pts = res.points;
    let n = 1;
    frames.push({ line: 0, pts, n, active: new Set(active), ring: null, last: 0, note: 'The first tree stands anywhere.' });
    steps.forEach(s => {
        if (s.kind === 'add') { n++; active.add(s.point); frames.push({ line: 2, pts, n, active: new Set(active), ring: s.from, last: s.point, note: 'Tree ' + (s.point + 1) + ' is planted near tree ' + (s.from + 1) + '. ' + (active.size === 1 ? '1 tree' : active.size + ' trees') + ' may still have room near ' + (active.size === 1 ? 'it.' : 'them.') }); }
        else { active.delete(s.point); frames.push({ line: 3, pts, n, active: new Set(active), ring: s.point, last: -1, note: '30 places near tree ' + (s.point + 1) + ' were all too close to others. It is done, and ' + active.size + (active.size === 1 ? ' is' : ' are') + ' left.' }); }
    });
    let closest = Infinity;
    for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) closest = Math.min(closest, Math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]));
    frames.push({ line: 4, pts, n, active: new Set(), ring: null, last: -1, note: 'The meadow is full. There are ' + pts.length + ' trees, and ' + res.tries.toLocaleString() + ' places were tried. The two closest are ' + closest.toFixed(1) + ' apart, and ' + pdR + ' was the least allowed.' });
    if (!pdPlayer) pdPlayer = new Player(document.getElementById('pdplayer'), { code: PD_CODE, frames: [], draw: pdDraw });
    pdPlayer.load(frames);
    pdPlayer.go(1e9);
}
function pdGrowth() {
    // a square with room for about n points at r = 1 (a maximal sample has about 0.63 points per r^2)
    growthChart(document.getElementById('pdgrowth'), { sizes: [500, 2000, 8000],
        make: n => Math.sqrt(n / 0.63),
        methods: [{ name: 'near the other trees', run: s => poissonDisk(s, s, 1).points.length, order: n => n },
                  { name: 'all over the meadow', run: s => dartThrowing(s, s, 1).points.length, order: n => n * n }] });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <label>distance <select id="pdr" onchange="pdRun()"><option>16</option><option selected>24</option><option>36</option></select></label>
  <button onClick="pdRun()">Another wood</button>
  <div id="pdplayer"></div>
  <div id="pdgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/1278780.1278807">Fast Poisson Disk Sampling in Arbitrary Dimensions</a> - Bridson (2007), the one-page sketch.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/7529.8927">Stochastic Sampling in Computer Graphics</a> - Cook (1986), on why such patterns avoid aliasing.</li>',
 '<li><a href="../welzl/index.html">Welzl\'s Smallest Enclosing Circle</a> - another randomised algorithm on points in the plane.</li>',
]
page('poisson-disk/index.html', 'Poisson Disk Sampling', body, 'cores/poisson-disk.js', demo_js, demo_html, 'pdRun(); pdGrowth();', further)
