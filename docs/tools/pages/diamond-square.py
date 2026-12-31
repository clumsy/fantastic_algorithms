import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Hold a string by its two ends. Pull the middle up or down a little. Now you have two shorter pieces, so do the same to each of them, but only half as hard. Then you have four pieces, and you go on.</p>
<p>After ten rounds the string looks like the skyline of a mountain range. Nobody told it what a mountain is.</p>
<p>If you do this with a square of cloth and not with a string, you get a whole landscape. Early computer games and flight simulators made their mountains like this, because it takes only a few lines and is very fast.</p>
<p>Alain Fournier, Don Fussell and Loren Carpenter published it in 1982. Carpenter had used the idea to fly over mountains in a short film, and that film got him a job at the company that later became Pixar.</p>
<p>I like it because one small rule, used again and again, is enough for a mountain.</p>

<h3 id="midpoints">A String and a Coin</h3>
<p>Both ends of the string are at height $0$. Take the average of two neighbours, toss a coin, and go up for heads and down for tails. In the first round by $8$, then by $4$, then by $2$:</p>
<table class="steps">
<thead><tr><th>round</th><th>coin</th><th colspan="9">heights</th></tr></thead>
<tbody>
<tr><td>0</td><td></td><td>0</td><td></td><td></td><td></td><td></td><td></td><td></td><td></td><td>0</td></tr>
<tr><td>1</td><td>H</td><td>0</td><td></td><td></td><td></td><td class="result">8</td><td></td><td></td><td></td><td>0</td></tr>
<tr><td>2</td><td>H T</td><td>0</td><td></td><td class="result">8</td><td></td><td>8</td><td></td><td class="result">0</td><td></td><td>0</td></tr>
<tr><td>3</td><td>T H H T</td><td>0</td><td class="result">2</td><td>8</td><td class="result">10</td><td>8</td><td class="result">6</td><td>0</td><td class="result">&minus;2</td><td>0</td></tr>
</tbody>
</table>
<p>Look at round 2. Between $0$ and $8$ the average is $4$. The coin says heads, so go up by $4$, and that gives $8$. On the right it says tails, and $4 - 4 = 0$.</p>
<p><b>What was set once never moves again.</b> The first rounds make the mountain, and the later ones make the rocks on it.</p>
<p><b>Why must the steps get smaller?</b> Two points that are close together should be at nearly the same height. If the last round pulled as hard as the first, you would get a hedgehog and not a mountain.</p>

<h3 id="how-rough">How Rough Should It Be?</h3>
<p>Above, the step was halved each time. You can also make it shrink more slowly. Then the small pieces stay wild, and the mountain gets rough:</p>
<img src="img/midpoint.svg" alt="left: the first three rounds on a string, each in blue over the round before in grey; right: three finished skylines from the same random numbers, a very jagged one, a medium one and a smooth one"/>
<table class="steps words">
<thead><tr><th>H</th><th>the step shrinks to</th><th>looks like</th></tr></thead>
<tbody>
<tr><td>1</td><td>50%</td><td>soft hills</td></tr>
<tr><td>0.6</td><td>66%</td><td>mountains</td></tr>
<tr><td>0.3</td><td>81%</td><td>broken glass</td></tr>
</tbody>
</table>
<p>One number is enough. It is called $H$, and the step shrinks to $2^{-H}$ of its size. All three skylines on the right come from the same coin tosses.</p>
<p><b>It looks the same from near and from far.</b> A piece of the mountain, made larger, looks like a mountain again. Real rocks are like that too. Without a person next to it, you can't tell a stone from a cliff in a photo. Such shapes are called fractals.</p>

<h3 id="diamonds-and-squares">From String to Cloth</h3>
<p>For a landscape you begin with a square and the heights of its four corners. One round has two steps, both with the same strength:</p>
<ol>
<li><b>The middle.</b> Take the average of the four corners and nudge it.</li>
<li><b>The middles of the four sides.</b> Each has two corners beside it and a middle above and below. Take the average of these and nudge it. At the edge of the map there are only three.</li>
</ol>
<p>Say the corners are $4$, $8$, $6$ and $2$. Their average is $5$, and the coin sends the middle up to $9$. For the upper side the neighbours are $4$, $8$ and $9$, so you begin with $7$ and nudge that.</p>
<p>Now you have four small squares. Halve the strength and do the same for each of them. A map of $513 \times 513$ points has nine rounds and takes a few milliseconds.</p>
<p>In the second step the four neighbours form a diamond. That is where the name comes from.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>You can see the grid.</b> The first few points are set early, and everything around them is an average of them. So peaks and creases tend to lie on straight lines. Gavin Miller complained about that as early as 1986. If you know where to look, you find it in many old games.</p>
<p><b>The size must fit.</b> The side needs $2^n + 1$ points, such as $257$ or $513$. If you need another size, make a larger map and cut it.</p>
<p><b>You need the whole map at once.</b> You can't ask for the height at one place alone. For a world without end that is a problem. There you take <a href="../fractal-noise/index.html">Perlin noise</a>, which has no creases either.</p>
<p><b>Nature isn't only random.</b> Rivers cut valleys, and rain washes the slopes. So games let water run over the map afterwards, and only then does it look real.</p>
<p>In books this is called midpoint displacement, and the square version is the diamond-square algorithm. A surface with the roughness $H$ has the fractal dimension $3 - H$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>landscape(n, H) {
  size <- 2^n
  set the four corners
  step <- size
  nudge <- 1
  while step > 1 {
    half <- step / 2
    for each square with side step:
      middle <- average of its 4 corners
                + random(-nudge, nudge)
    for each middle of a side:
      it <- average of its 3 or 4 neighbours
            at distance half
            + random(-nudge, nudge)
    step <- half
    nudge <- nudge / 2^H
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Make a landscape with light from the upper left. Move the slider for the roughness. The random numbers stay the same, so the large mountains stay where they are, and only the small rocks change.</p>
'''
demo_js = ESC + r'''

let dsSeed = 7;
function dsRun(newSeed) {
    if (newSeed) dsSeed = 1 + Math.floor(Math.random() * 1e9);
    const n = +document.getElementById('dsn').value, H = +document.getElementById('dsh').value;
    document.getElementById('dshv').textContent = H.toFixed(2);
    const t0 = performance.now(), { N, h } = diamondSquare(n, H, dsSeed), ms = performance.now() - t0;
    let lo = Infinity, hi = -Infinity; for (const v of h) { if (v < lo) lo = v; if (v > hi) hi = v; }
    const cv = document.getElementById('dscv'); cv.width = N; cv.height = N;
    const ctx = cv.getContext('2d'), img = ctx.createImageData(N, N), sea = lo + 0.45 * (hi - lo), scale = 6 * N / (hi - lo);
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
        const v = h[y * N + x], z = (v - lo) / (hi - lo);
        const dx = h[y * N + Math.min(N - 1, x + 1)] - h[y * N + Math.max(0, x - 1)], dy = h[Math.min(N - 1, y + 1) * N + x] - h[Math.max(0, y - 1) * N + x];
        const shade = Math.max(0.35, Math.min(1.25, 0.9 - (dx + dy) * scale / N));
        let c = v < sea ? [40, 90, 160 + 70 * z] : z < 0.5 ? [200, 190, 140] : z < 0.75 ? [70, 135, 60] : z < 0.9 ? [125, 110, 95] : [240, 240, 240];
        if (v >= sea) c = c.map(t => Math.min(255, t * shade));
        img.data.set([c[0], c[1], c[2], 255], 4 * (y * N + x));
    }
    ctx.putImageData(img, 0, 0);
    document.getElementById('dsnote').textContent = N + ' × ' + N + ' points, H = ' + H.toFixed(2) + '. The nudges shrink to ' + Math.round(100 * 2 ** -H) + '% each round, ' + ms.toFixed(0) + ' ms.';
}
'''
demo_html = r'''
<div id="demo">
  <label>size <select id="dsn" onchange="dsRun(false)"><option value="6">65</option><option value="7">129</option><option value="8" selected>257</option><option value="9">513</option></select></label>
  <label>rough <input type="range" id="dsh" min="0.1" max="1" step="0.05" value="0.7" oninput="dsRun(false)"/> <span id="dshv">0.70</span> smooth</label>
  <button onClick="dsRun(true)">Another landscape</button>
  <div><canvas id="dscv" width="257" height="257" style="width: 320px; height: 320px; image-rendering: pixelated; border: 1px solid gray;"></canvas></div>
  <p id="dsnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/358523.358553">Computer Rendering of Stochastic Models</a> - Fournier, Fussell and Carpenter (1982).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/15886.15890">The Definition and Rendering of Terrain Maps</a> - Miller (1986), the diamond-square form and its creases.</li>',
 '<li>The Fractal Geometry of Nature - Mandelbrot (1982), fractional Brownian motion as a model of landscapes.</li>',
]
page('diamond-square/index.html', 'Diamond-Square Terrain', body, 'cores/diamond-square.js', demo_js, demo_html, 'dsRun(false);', further)
