import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Choose a number $c$. Begin with $0$. Then square, add $c$, and do it again and again. What happens?</p>
<p>With $c = 1$ you get $0, 1, 2, 5, 26, 677$, and soon it is larger than anything. With $c = -1$ you get $0, -1, 0, -1$, and it stays like that for ever.</p>
<p>So there are two kinds of numbers. Some run away and some stay. Colour each of them by its kind, and you have the most famous picture in mathematics. It has bulbs, spirals and lightning, and if you look closer, there is always more.</p>
<p>Benoit Mandelbrot saw it for the first time in 1980, on a printer at IBM. The first pictures were so coarse that people took the fine threads for dirt.</p>
<p>I like it because one line of calculation makes something that nobody could have thought up.</p>

<h3 id="five-numbers">Five Numbers</h3>
<p>Try some numbers by hand, or with a calculator:</p>
<table class="steps">
<thead><tr><th>c</th><th>what you get</th><th>larger than 2 after</th></tr></thead>
<tbody>
<tr><td>1</td><td>0, 1, 2, 5</td><td class="result">3 steps</td></tr>
<tr><td>0.5</td><td>0, 0.5, 0.75, 1.06, 1.63, 3.15</td><td class="result">5 steps</td></tr>
<tr><td>0.3</td><td>0, 0.3, 0.39, 0.45, 0.50, &hellip;</td><td class="result">12 steps</td></tr>
<tr><td>0.25</td><td>0, 0.25, 0.31, 0.35, 0.37, &hellip;</td><td>never</td></tr>
<tr><td>&minus;1</td><td>0, &minus;1, 0, &minus;1</td><td>never</td></tr>
</tbody>
</table>
<p><b>Once it is larger than $2$, it never comes back.</b> Squaring then makes it grow faster than adding $c$ could pull it down. So you can stop there.</p>
<p>And count the steps! Numbers that are nearly good take long to run away. This count is what gives the picture its colours.</p>

<h3 id="from-line-to-plane">From a Line to a Picture</h3>
<p>So far all numbers lie on a line. For a picture you need two directions. That is what <em>complex</em> numbers are for. Each one is a point in the plane, with one number to the right and one upwards.</p>
<p><b>How do you square a point?</b> Look at its distance from the middle and at its direction. Square the distance and double the angle. So the point turns round the middle while it moves in or out. That is where the spirals come from.</p>
<p>In a program it is two lines. If the point is $(x, y)$, the next one is $x^2 - y^2 + a$ and $2xy + b$, where $c = (a, b)$.</p>
<p>Now take each pixel of the screen as one $c$, count its steps, and choose a colour. If it hasn't run away after $500$ steps, paint it black. That is the whole program.</p>

<h3 id="smooth-colouring">No More Stripes</h3>
<p>The steps are whole numbers, so you get stripes. One area took $7$ steps, the next one $8$. It looks like a map with lines of equal height.</p>
<p>But not all points with $7$ steps are alike. One only just got over the line, and another shot far beyond it. So look at how far it went, and make a fraction out of that, such as $7.3$. Then the colours flow into each other.</p>
<p>It works best if you let the points run a little longer, up to a distance of $256$ and not only $2$. Then the fraction comes out very exactly:
$$7.3\ldots = n + 1 - \log_2 \log |z|.$$</p>

<h3 id="distance-estimation">Threads Finer Than a Pixel</h3>
<p>From the black shape run threads that are finer than any pixel. If you look only at the middle of each pixel, you miss most of them, and they turn into dust.</p>
<p><b>So ask another question.</b> Not "is this point black?" but "how far is it to the nearest black point?" If that is less than a pixel, paint the pixel dark. Then the threads are whole again.</p>
<p>You can really find that distance, while you calculate. Follow a second number that says how strongly a tiny change of $c$ is stretched. If a tiny change makes a huge difference at the end, the border is very near. It costs one more multiplication for each step.</p>

<h3 id="skipping-work">Where the Time Goes</h3>
<p>The black points are the expensive ones. They never run away, so each takes all $500$ steps. There are three ways to save that:</p>
<ol>
<li><b>Know the two largest pieces.</b> The big heart and the circle to its left have exact formulas. If a point is in there, paint it black at once.</li>
<li><b>Look only at the border.</b> Take a rectangle and work out its edge. If all pixels of the edge have the same colour, fill the inside with it. If not, cut the rectangle in four and look again.</li>
<li><b>Use all the processors.</b> No pixel needs to know about another one.</li>
</ol>
<img src="img/subdivision.svg" alt="the Mandelbrot picture in grey, with many rectangles that were filled after looking only at their edge, blue ones outside and red ones inside the black shape"/>
<p>Everything within the coloured rectangles was never calculated.</p>
<p><b>Why may you trust the edge?</b> The black shape is in one piece. Adrien Douady and John Hubbard proved that, although it looks like many islands. So a black island can't hide in a rectangle whose edge isn't black at all.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Take more steps when you go deeper.</b> $500$ are enough at the beginning. After a zoom by a million you need several thousand, or large parts turn black that shouldn't.</p>
<p><b>The numbers run out of digits.</b> Usual numbers have about $16$. After a zoom by $10^{13}$ all neighbours have the same value, and you see blocks. Then you need longer numbers, and they are much slower.</p>
<p><b>Hold $c$ still and change the beginning</b>, and you get another family of pictures, the Julia sets. There is one for every point of the plane.</p>
<p>Other pictures that come out of a very short rule are in <a href="../chaos-game/index.html">the chaos game</a> and <a href="../l-systems/index.html">L-systems</a>.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>steps(a, b) {                       # c = (a, b)
  if c is in the heart or in the circle: black
  (x, y) <- (0, 0)
  for n in 1..500 {
    (x, y) <- (x^2 - y^2 + a, 2 * x * y + b)
    d <- distance of (x, y) from the middle
    if d > 256:
      return n + 1 - log2(log(d))
  }
  return black
}

fill(rectangle) {
  work out all pixels of its edge
  if they are all the same: fill the inside
  else if it is small: work out the inside
  else: cut it in four, and fill each part
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click to go four times deeper at that place, and hold shift to go back. Change the colours and see the stripes appear and disappear. Below the picture you read how many pixels were really calculated.</p>
'''
demo_js = ESC + r'''

let mbView = { cx: -0.6, cy: 0, w: 3.2 };
function mbRender() {
    const W = 360, H = 270, mode = document.getElementById('mbm').value, maxIter = +document.getElementById('mbi').value;
    const view = { x0: mbView.cx - mbView.w / 2, y0: mbView.cy - mbView.w * H / W / 2, w: mbView.w }, scale = view.w / W, t0 = performance.now();
    const cv = document.getElementById('mbcv'), ctx = cv.getContext('2d'), img = ctx.createImageData(W, H);
    let computed = W * H;
    if (mode === 'bands') {
        const ms = renderMS(W, H, view, maxIter); computed = ms.computed;
        for (let k = 0; k < W * H; k++) { const n = ms.counts[k], c = n >= maxIter ? [0, 0, 0] : n % 2 ? [37, 99, 235] : [235, 240, 255]; img.data.set([c[0], c[1], c[2], 255], 4 * k); }
    } else {
        for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
            const r = escape(view.x0 + (i + 0.5) * scale, view.y0 + (H - j - 0.5) * scale, maxIter);
            let c;
            if (r.inside) c = [0, 0, 0];
            else if (mode === 'distance') { const t = Math.min(1, r.dist / scale / 2); c = [255 * t, 255 * t, 255 * (0.3 + 0.7 * t)]; }
            else c = mbPalette(Math.sqrt(r.smooth) / 3);
            img.data.set([c[0], c[1], c[2], 255], 4 * (j * W + i));
        }
    }
    ctx.putImageData(img, 0, 0);
    document.getElementById('mbnote').textContent = 'Middle ' + mbView.cx.toPrecision(10) + (mbView.cy >= 0 ? ' + ' : ' − ') + Math.abs(mbView.cy).toPrecision(10) + 'i, width ' + mbView.w.toExponential(2) + ', ' + maxIter + ' steps at most, ' + (performance.now() - t0).toFixed(0) + ' ms' +
        (mode === 'bands' ? '; Mariani-Silver computed ' + (100 * computed / (W * H)).toFixed(0) + '% of the pixels.' : '.') + (mbView.w < 1e-13 ? ' Doubles run out of precision about here.' : '');
}
const MB_STOPS = [[10, 20, 70], [40, 100, 200], [240, 240, 240], [255, 160, 30], [120, 40, 10]];
function mbPalette(t) {                         // a repeating ramp: navy, blue, white, orange, brown
    t = (t % 1 + 1) % 1 * (MB_STOPS.length - 1);
    const k = Math.floor(t), f = t - k, a = MB_STOPS[k], b = MB_STOPS[k + 1];
    return [a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1]), a[2] + f * (b[2] - a[2])];
}
function mbClick(e) {
    const cv = document.getElementById('mbcv'), r = cv.getBoundingClientRect(), W = 360, H = 270;
    const i = (e.clientX - r.left) / r.width * W, j = (e.clientY - r.top) / r.height * H;
    mbView.cx += (i / W - 0.5) * mbView.w; mbView.cy -= (j / H - 0.5) * mbView.w * H / W;
    mbView.w *= e.shiftKey ? 4 : 0.25;
    mbRender();
}
'''
demo_html = r'''
<div id="demo">
  <label>colour <select id="mbm" onchange="mbRender()"><option value="smooth" selected>smooth</option><option value="distance">by distance</option><option value="bands">stripes</option></select></label>
  <label>steps <select id="mbi" onchange="mbRender()"><option>100</option><option selected>500</option><option>2000</option></select></label>
  <button onClick="mbView = { cx: -0.6, cy: 0, w: 3.2 }; mbRender()">Back to the start</button>
  <button onClick="mbView = { cx: -0.7436438870371587, cy: 0.1318259042053566, w: 0.0005 }; mbRender()">Seahorse valley</button>
  <div><canvas id="mbcv" width="360" height="270" onclick="mbClick(event)" style="width: 360px; max-width: 100%; border: 1px solid gray; cursor: zoom-in;"></canvas></div>
  <p id="mbnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1111/j.1749-6632.1980.tb29690.x">Fractal Aspects of the Iteration of z → λz(1 − z) for Complex λ and z</a> - Mandelbrot (1980).</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-1-4612-3784-6">The Science of Fractal Images</a> - Peitgen and Saupe, eds. (1988), with the distance estimator.</li>',
 '<li>Étude dynamique des polynômes complexes - Douady and Hubbard (1984-85), Publications Mathématiques d\'Orsay, connectedness of the set.</li>',
]
page('mandelbrot/index.html', 'Rendering the Mandelbrot Set', body, 'cores/mandelbrot.js', demo_js, demo_html, 'mbRender();', further)
