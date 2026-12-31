import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Frost on a window grows into feathers. Lightning forks. Between two layers of stone you sometimes find something that looks like a fern and never was a plant. Who has told them where to branch?</p>
<p>Nobody. You can see it for yourself with a computer. Put down one grain. Then let a second one stagger in from somewhere, like a drunk man. When it touches the first, it sticks. Then comes the next one, and the next.</p>
<p>You would expect a round lump. But after a few thousand grains there stands a little tree with fine branches.</p>
<p>It is the same with zinc that is laid down from a liquid, with water that is pressed into oil, and with bacteria that have little to eat.</p>
<p>I like it because there is no rule about branches anywhere. They come by themselves.</p>

<h3 id="why-it-branches">Seven Grains</h3>
<p>To see why, take a small lump of seven grains, five in a row and two on top of them. Now the eighth comes staggering in. Where does it stick? I worked out the chances for every place:</p>
<img src="img/chance.svg" alt="seven grains, five in a row and two on top of the middle one; the numbers around them are the chances in percent; 14 at both ends of the row, 13 at the top, 9 below the ends, 7 above them, 4 below the middle, and 0 in the two corners"/>
<table class="steps words">
<thead><tr><th>where</th><th>chance</th></tr></thead>
<tbody>
<tr><td>at each end of the row</td><td class="result">14 %</td></tr>
<tr><td>at the top</td><td class="result">13 %</td></tr>
<tr><td>below the middle</td><td>4 %</td></tr>
<tr><td>in the corner beside the two grains</td><td>0 %</td></tr>
</tbody>
</table>
<p><b>Whoever sticks out catches the next one.</b> To get into the corner, the grain would have to pass between the arms without touching either of them. But there is no way in without touching.</p>
<p>So the ends get longer. And the longer they are, the more they catch. The gaps between them starve. If a small bump comes about somewhere by chance, it sticks out a little, and soon it is a new branch. That is all.</p>

<h3 id="large">Four Thousand Grains</h3>
<p>This is what comes out in the end. The dark grains came first and the light ones last:</p>
<img src="img/cluster.svg" alt="a tree-like shape of 4,000 grains with many long branching arms; the early grains in the middle are dark, the late ones at the tips are light"/>
<p>Almost all the light ones are at the tips. In the middle hardly anything has happened for a long time.</p>
<p>How thin is it? If you make a disc twice as wide, it contains four times as many grains. Here it is only about $3.3$ times as many. It is more than a line, where there would be twice as many, and less than an area. Such things are called fractals. More about that is in <a href="../box-counting/index.html">counting boxes</a>.</p>
<p>I also tried what happens if the grains don't stagger but simply appear at a random place on the edge. That gives a round, dense lump. So it really is the staggering that makes the branches.</p>

<h3 id="making-it-fast">So That It Doesn't Take for Ever</h3>
<p>A drunk man needs a very long time to get anywhere. Three tricks help, and they hardly change anything about the picture:</p>
<ul>
<li><b>Begin close by.</b> Let each grain start on a circle just outside the lump. Whoever comes from far away has to cross this circle somewhere anyway, and every place is equally likely.</li>
<li><b>Give up the lost ones.</b> If one wanders far away, take a new one.</li>
<li><b>Take large steps.</b> If the lump is ten steps away, nothing can happen in the next ten steps. So jump to a random place on a circle around you that doesn't touch the lump yet.</li>
</ul>
<p>With these tricks $6{,}000$ grains take less than a fifth of a second.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>There are many ways to let shapes grow, and each looks different:</p>
<ul>
<li><b>Frost, lightning, corals, rivers.</b> Take this.</li>
<li><b>Real plants with leaves and regular branches.</b> For that you need rules, see <a href="../l-systems/index.html">letters that grow</a>.</li>
<li><b>Mountains and clouds.</b> See <a href="../fractal-noise/index.html">noise in layers</a>.</li>
<li><b>The branches should be thicker.</b> Let a grain stick only now and then. Then it bounces off a few times and gets deeper in between the arms.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Not all from the same side.</b> If you always let the grains in from above, you get a forest and not a star. That can be pretty too, but it is something else.</p>
<p><b>The squares show through.</b> The grains only go up, down, left and right. With very many of them the shape gets four corners. If that bothers you, let them go in any direction.</p>
<p><b>Don't jump too far.</b> The jump must end before the lump. Otherwise a grain lands inside it.</p>
<p><b>Nobody gets the same picture twice.</b> If you want to show it to somebody, remember the number with which your random numbers began.</p>
<p>Thomas Witten and Leonard Sander described it in 1981. In books it has the long name diffusion-limited aggregation, because only as much can grow as comes staggering in.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>grow(how_many) {
  lump <- one grain in the middle
  while the lump has fewer than how_many {
    p <- a random place on a circle around the lump
    repeat {
      if p is much too far away
        begin again with a new grain
      if p touches the lump {
        p sticks and belongs to it now
        stop
      }
      if the lump is still far away
        jump just as far, in a random direction
      else
        one step up, down, left or right
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Watch it grow. The first grains are blue and the last ones nearly white. Then let the grains stick only now and then. What do the branches look like, and why?</p>
'''
demo_js = ESC + r'''

let dlTimer = null;
function dlRun() {
    if (dlTimer) clearTimeout(dlTimer);
    const N = +document.getElementById('dln').value, p = +document.getElementById('dlp').value, S = 401;
    const cv = document.getElementById('dlcv'), ctx = cv.getContext('2d'), img = ctx.createImageData(S, S);
    ctx.clearRect(0, 0, S, S);
    // grow the whole cluster first, recording arrivals; then reveal them over a second or so
    const arrivals = [], rnd = Math.random;
    const t0 = performance.now();
    const r = p >= 1 ? dla(N, S, rnd, (x, y, k) => arrivals.push(x, y)) : dlaSticky(N, S, p, (x, y) => arrivals.push(x, y));
    const ms = performance.now() - t0;
    const total = arrivals.length / 2;
    let shown = 0;
    const frame = () => {
        const upto = Math.min(total, shown + Math.ceil(total / 60));
        for (let k = shown; k < upto; k++) {
            const x = arrivals[2 * k], y = arrivals[2 * k + 1], t = k / Math.max(1, total);
            img.data.set([70 + 185 * t, 130 + 110 * t, 255, 255], 4 * (y * S + x));      // blue at the core to near white at the tips
        }
        img.data.set([255, 80, 40, 255], 4 * (200 * S + 200));
        shown = upto; ctx.putImageData(img, 0, 0);
        if (shown < total) dlTimer = setTimeout(frame, 16);
    };
    frame();
    const pts = r.pts, D = massRadiusDimension(pts, 5, r.rmax / 2);
    document.getElementById('dlnote').textContent = r.n.toLocaleString('en-US') + ' grains, the furthest ' + r.rmax.toFixed(0) + ' steps from the middle, grown in ' + ms.toFixed(0) + ' thousandths of a second. Twice as wide means ' + (2 ** D).toFixed(1) + ' times as many grains.' + (r.n < N ? ' It reached the edge of the picture before there were ' + N.toLocaleString('en-US') + '.' : '');
}
// the same growth, but a walker that touches the cluster only sticks with probability p, and otherwise keeps walking
function dlaSticky(N, S, p, onStick) {
    const grid = new Uint8Array(S * S), c = S >> 1, idx = (x, y) => y * S + x, near = (x, y) => grid[idx(x + 1, y)] | grid[idx(x - 1, y)] | grid[idx(x, y + 1)] | grid[idx(x, y - 1)];
    grid[idx(c, c)] = 1; let rmax = 1, n = 1; const pts = [[0, 0]];
    while (n < N) {
        const launch = rmax + 5, kill = Math.min(c - 3, 3 * rmax + 20); if (launch >= c - 3) break;
        const a = 2 * Math.PI * Math.random(); let x = Math.round(c + launch * Math.cos(a)), y = Math.round(c + launch * Math.sin(a));
        for (;;) {
            const dx = x - c, dy = y - c, r = Math.hypot(dx, dy);
            if (r > kill) break;
            if (r > rmax + 4) { const j = Math.floor(r - rmax - 2), b = 2 * Math.PI * Math.random(); x = Math.round(x + j * Math.cos(b)); y = Math.round(y + j * Math.sin(b)); continue; }
            if (near(x, y) && Math.random() < p) { grid[idx(x, y)] = 1; n++; pts.push([dx, dy]); if (r > rmax) rmax = r; onStick(x, y); break; }
            let nx = x, ny = y; const k = Math.floor(4 * Math.random()); if (k === 0) nx++; else if (k === 1) nx--; else if (k === 2) ny++; else ny--;
            if (!grid[idx(nx, ny)]) { x = nx; y = ny; }
        }
    }
    return { n, rmax, pts };
}
'''
demo_html = r'''
<div id="demo">
  <label>grains <select id="dln"><option>2000</option><option selected>8000</option><option>20000</option></select></label>
  <label>a grain sticks <select id="dlp"><option value="1" selected>at once</option><option value="0.3">3 times in 10</option><option value="0.05">once in 20</option></select></label>
  <button onClick="dlRun()">Let it grow</button>
  <div><canvas id="dlcv" width="401" height="401" style="width: 401px; max-width: 100%; border: 1px solid gray; background: #111;"></canvas></div>
  <p id="dlnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1103/PhysRevLett.47.1400">Diffusion-Limited Aggregation, a Kinetic Critical Phenomenon</a> - Witten and Sander (1981).</li>',
 '<li><a rel="external" href="https://doi.org/10.1103/PhysRevB.27.5686">Diffusion-Limited Aggregation</a> - Witten and Sander (1983), the longer treatment.</li>',
]
page('diffusion-limited-aggregation/index.html', 'Diffusion-Limited Aggregation', body, 'cores/diffusion-limited-aggregation.js', demo_js, demo_html, 'dlRun();', further)
