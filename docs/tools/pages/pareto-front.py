import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are looking for a laptop. It should be fast, and its battery should last for a long time. The shop has two hundred of them. How do you find the right one?</p>
<p>First throw out the ones that nobody would take. If one laptop is slower than another <em>and</em> its battery is empty sooner, you can strike it off. For that you needn't even know what matters more to you.</p>
<p>In the end only a few are left. Each of them has something in its favour, and only now do you have to think about what you want. Among two hundred laptops it is usually about six.</p>
<p>The same helps with flats, flights and investments, with everything where you can't have it all. Engineers do it too. Lighter or stronger, but not worse in both.</p>
<p>I like it because you can decide a lot without deciding anything.</p>

<h3 id="dominance">Five Laptops</h3>
<p>For each of them we have two marks from 0 to 10, one for speed and one for the battery:</p>
<table class="steps">
<thead><tr><th></th><th>A</th><th>B</th><th>C</th><th>D</th><th>E</th></tr></thead>
<tbody>
<tr><td>speed</td><td>9</td><td>7</td><td>6</td><td>3</td><td>2</td></tr>
<tr><td>battery</td><td>2</td><td>5</td><td>4</td><td>8</td><td>6</td></tr>
</tbody>
</table>
<p>B is better than C in both, 7 against 6 and 5 against 4. So C is out. D is better than E in both, so E is out as well. Between A, B and D you can't say anything. A is the fastest, D has the best battery, and B has something of both.</p>

<h3 id="one-sweep">Without Comparing Each with Each</h3>
<p>With five that is quickly done. But for a million you can't compare each with every other. It can be done in one walk.</p>
<p>Sort them by speed, the fastest first. Then walk along the row and remember only one thing, <b>the best battery so far</b>:</p>
<table class="steps words">
<thead><tr><th>laptop</th><th>battery</th><th>best so far</th><th>stays?</th></tr></thead>
<tbody>
<tr><td>A</td><td>2</td><td>none</td><td class="result">yes</td></tr>
<tr><td>B</td><td>5</td><td>2</td><td class="result">yes, a new record</td></tr>
<tr><td>C</td><td>4</td><td>5</td><td>no</td></tr>
<tr><td>D</td><td>8</td><td>5</td><td class="result">yes, a new record</td></tr>
<tr><td>E</td><td>6</td><td>8</td><td>no</td></tr>
</tbody>
</table>
<p>Why is that enough? Everybody who stood in the row before is faster. So a laptop can only stay if its battery beats all of these, and for that you need to know only the best one.</p>
<p>Draw the laptops as points, and those that are left look like a staircase:</p>
<img src="img/front.svg" alt="twenty laptops as points, speed to the right and battery upwards; four blue ones form a staircase from the top left to the bottom right, and a light blue rectangle shows everything that one of them beats"/>
<p>Every step to the right means faster, but with a weaker battery. There is always something you have to give up.</p>

<h3 id="how-big-is-the-front">How Many Are Left?</h3>
<p>Surprisingly few. Suppose the marks have nothing to do with each other. Then the first in the row always stays. The second stays if it has the better battery of the two, so with a chance of one half. The third must be the best of three, so one third, and so on. In all that makes</p>
<p>$$1 + \tfrac12 + \tfrac13 + \tfrac14 + \cdots$$</p>
<p>and this grows very slowly. For two hundred laptops it is about 6, and for a million it is only 14.</p>
<p>But it changes if you add more marks, for the price, the weight and the screen. Then nearly everybody is good at something. With ten marks nearly all are left, and you are no better off than before.</p>

<h3 id="three-marks">With a Third Mark</h3>
<p>With the price as a third mark the walk works as well. You sort by speed again. But now a single record isn't enough, because one laptop may have the best battery and another the best price. So you remember a small staircase of these two, and look with every newcomer whether it lies under it. The staircase is sorted, so you find the right step quickly.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you want in the end:</p>
<ul>
<li><b>Everything that isn't worse in all respects.</b> Take this.</li>
<li><b>You know that speed counts twice as much as the battery.</b> Then simply work out one number for each and take the largest.</li>
<li><b>Only the outermost points in every direction.</b> That is the <a href="../convex-hull/index.html">rubber band around the points</a>. It leaves out laptops that are good at both but not the best at anything.</li>
<li><b>New ones keep coming.</b> Then keep the staircase in a search tree. Look where the newcomer belongs, and throw out the steps that it beats.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Is more always better?</b> With the price it is the other way round. Put a minus in front of it first.</p>
<p><b>The same speed twice.</b> Then the one with the better battery must come first. Otherwise the worse one stays, although it is beaten.</p>
<p><b>Exactly the same marks.</b> Two equal laptops don't beat each other. Decide whether you want to keep both.</p>
<p><b>Rounded marks.</b> 7.4 and 7.6 are hardly different. If you count that as "better", more are struck off than is sensible.</p>
<p>It is named after the economist Vilfredo Pareto. In databases it is called a skyline.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>not_beaten(laptops) {      # speed and battery
  sort them, fastest first
      (with equal speed the better battery first)
  best <- nothing yet
  for each laptop in this order
    if its battery is better than best {
      keep it
      best <- its battery
    }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each point is a laptop, further to the right is faster, and further up its battery lasts longer. The blue ones are left. Drag the points, click to add one, or click twice to remove one. How do you get as many as possible onto the staircase? The second button tries it with a hundred thousand and with three marks.</p>
'''
demo_js = ESC + r'''

let pfP = [];
function pfRandom(n) {                              // in place: the drag handler holds this array
    pfP.length = 0;
    for (let i = 0; i < n; i++) {                   // in a quarter disk, so the front curves and holds more points
        const r = 300 * Math.sqrt(Math.random()), a = Math.random() * Math.PI / 2;
        pfP.push([Math.round(20 + r * Math.cos(a) * 1.2), Math.round(320 - r * Math.sin(a))]);
    }
    pfDraw();
}
function pfDraw() {
    const W = 400, H = 340, data = pfP.map(([x, y]) => [x, H - y]);     // SVG y points down; larger is better upwards
    const front = new Set(pareto2d(data)), F = [...front].sort((a, b) => pfP[a][0] - pfP[b][0]);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%; cursor: crosshair; border: 1px solid #ccc;" xmlns="http://www.w3.org/2000/svg" aria-label="laptops as points, and the ones that are left">';
    if (F.length) { const m = F[F.length >> 1]; svg += '<rect x="0" y="' + pfP[m][1] + '" width="' + pfP[m][0] + '" height="' + (H - pfP[m][1]) + '" fill="#eef2ff"/>'; }
    if (F.length) {
        let d = 'M0,' + pfP[F[0]][1];
        F.forEach((i, k) => { d += ' L' + pfP[i][0] + ',' + pfP[i][1] + ' L' + pfP[i][0] + ',' + (k + 1 < F.length ? pfP[F[k + 1]][1] : H); });
        svg += '<path d="' + d + '" fill="none" stroke="blue" stroke-dasharray="5,3" stroke-width="1.5"/>';
    }
    pfP.forEach(([x, y], i) => svg += '<circle data-i="' + i + '" cx="' + x + '" cy="' + y + '" r="6" fill="' + (front.has(i) ? 'blue' : 'white') + '" stroke="' + (front.has(i) ? 'blue' : 'black') + '" stroke-width="1.5" style="cursor: grab;"/>');
    const host = document.getElementById('pffig');
    host.innerHTML = svg + '</svg>';
    document.getElementById('pfnote').textContent = 'Of ' + pfP.length + ' laptops ' + front.size + (front.size === 1 ? ' is' : ' are') + ' left. For each of the others there is one that is better in both.';
}
function pfRun3d() {
    const n = 100000, P = Array.from({ length: n }, () => [Math.random(), Math.random(), Math.random()]);
    let t = performance.now(); const f3 = pareto3d(P).length; const ms3 = performance.now() - t;
    t = performance.now(); const f2 = pareto2d(P.map(p => [p[0], p[1]])).length; const ms2 = performance.now() - t;
    let H = 0, E3 = 0; for (let i = 1; i <= n; i++) { H += 1 / i; E3 += H / i; }
    document.getElementById('pf3d').textContent = 'Of ' + n.toLocaleString() + ' laptops with two marks ' + f2 + ' are left (on average it is ' + H.toFixed(1) + '), and that took ' + ms2.toFixed(0) + ' ms. With three marks ' + f3 + ' are left (on average ' + E3.toFixed(1) + '), and that took ' + ms3.toFixed(0) + ' ms.';
}
function pfGrowth() {
    growthChart(document.getElementById('pfgrowth'), { sizes: [1000, 10000, 100000],
        make: n => Array.from({ length: n }, () => { const a = Math.random(), b = Math.random() * (1 - a); return [a, b, 1 - a - b]; }),
        methods: [{ name: 'one walk', run: P => pareto3d(P).length, order: n => n * Math.log2(n) },
                  { name: 'each with each', run: P => paretoBrute(P).length, order: n => n * n }],
        same: (a, b) => a === b });
}
function pfInit() {
    pfRandom(24);
    editable(document.getElementById('pffig'), { points: pfP, add: true, remove: true, onChange: () => pfDraw() });
}
'''
demo_html = r'''
<script src="../livefig.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <button onClick="pfRandom(24)">Other laptops</button>
  <button onClick="pfRun3d()">100,000 laptops</button>
  <div id="pffig"></div>
  <p id="pfnote"></p>
  <p id="pf3d"></p>
  <p>Here each of $n$ laptops has three marks that always add up to the same, so nobody is beaten. That is the hardest case.</p>
  <div id="pfgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/321906.321910">On Finding the Maxima of a Set of Vectors</a> - Kung, Luccio and Preparata (1975), the sweeps and the divide and conquer.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/ICDE.2001.914855">The Skyline Operator</a> - Börzsönyi, Kossmann and Stocker (2001), the same question as a database query.</li>',
 '<li><a href="../convex-hull/index.html">Convex Hull by Monotone Chain</a> - another sorted sweep that keeps only the outermost points.</li>',
]
page('pareto-front/index.html', 'Pareto Fronts', body, 'cores/pareto-front.js', demo_js, demo_html, 'pfInit(); pfGrowth();', further)
