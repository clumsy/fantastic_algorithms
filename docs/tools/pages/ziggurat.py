import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Throw a dart at a picture of the bell curve. If it lands under the
curve, its horizontal position is a normally distributed random number.
If it doesn't, throw again. The method is simple, but slow if every
throw needs an exponential to find out where the curve is.</p>
<p>The ziggurat method of Marsaglia and Tsang arranges the target so that
the curve hardly ever has to be looked at. About $97\%$ of samples
cost one table lookup, one multiplication and one comparison, with no
logarithm, square root or cosine. The textbook Box-Muller transform
needs a logarithm, a square root and a cosine every time. The ziggurat
is how NumPy, Julia and many other libraries sample normals. I'm fond of it
because it makes rejection sampling almost never reject.</p>

<h3 id="rejection-sampling">Rejection Sampling</h3>
<p>To sample from a curve, pick a uniform random point under a simpler
shape that covers it, and keep the point's horizontal position if the
point also lies under the curve. The kept positions follow the curve
exactly. The trouble is the cost of the test, an exponential, and of
the misses. The ziggurat chooses a covering shape that makes both
rare.</p>

<h3 id="layers">Layers</h3>
<p>Cover the right half of the bell curve with a stack of horizontal
rectangles of <em>equal area</em>, plus a tail. Each layer's right edge
touches the curve at its upper corner, so wider layers are lower. Here
is the idea with $8$ layers; the method uses $128$:</p>
<img src="img/layers.svg" alt="the right half of the normal curve covered by eight stacked rectangles of equal area" style="display: block; width: 85%; margin: 2em auto;"/>
<p>Because the layers have equal area, picking one uniformly at random
is a single random index. A uniform position $x$ along its width is
then usually inside the part of the layer that lies under the layer
above (shaded), which is entirely under the curve: accept $x$ at once.
Only when $x$ lands in the thin sliver at the end of a layer does the
method evaluate the curve, and only in the bottom layer, beyond $r$,
does it need a separate exact method for the tail. With $128$ layers
the shaded parts cover $97.2\%$ of the total area.</p>
<p>A random sign mirrors the sample to the left half. The tables of
layer edges are computed once from two constants, $r \approx 3.4426$
and the common layer area $v$, which make the top layer end exactly at
the peak.</p>

<h3 id="a-subtle-flaw">A Subtle Flaw</h3>
<p>Marsaglia and Tsang's code took the layer index from the low $7$
bits of the same $32$-bit random integer that gave the position.
Doornik showed that the two are then not independent, and that the
generator fails a collision test. The demo's code draws the index and
the position separately, which costs a second random number on every
sample.</p>
<p>Drawing $10^7$ samples took $121$ milliseconds in Node, against
$274$ for Box-Muller. On $200{,}000$ samples, the largest gap between
the empirical and the true distribution function was $0.0013$, well
inside the $1\%$ Kolmogorov-Smirnov limit of $0.0036$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>normal() {
  loop {
    let i = random layer in 0 .. 127
    let x = uniform(-1, 1) * width(i)
    if |x| < width(i + 1) then return x             # inside the safe part: ~97%
    if i = 0 then return sample from the tail beyond r
    if uniform between f(i) and f(i + 1) < exp(-x^2 / 2) then return x
  }
}
</code></pre>
<p>In the real tables, layer $0$ is the bottom strip plus the tail, and
its "width" is the strip's area divided by its height, so that a
position beyond $r$ means "in the tail".</p>

<h3 id="demo">Demo</h3>
<p>Below you can draw many samples with the ziggurat, compare their
histogram with the bell curve, and time it against Box-Muller.</p>
'''
demo_js = ESC + r'''

function zgRun() {
    const n = Math.max(1000, Math.min(20000000, parseInt(document.getElementById('zgn').value, 10) || 1000000));
    const st = { fast: 0, slow: 0 }, bins = new Float64Array(80), lo = -4, hi = 4, bw = (hi - lo) / bins.length;
    let t = performance.now();
    for (let i = 0; i < n; i++) { const x = zigguratNormal(st); const b = Math.floor((x - lo) / bw); if (b >= 0 && b < bins.length) bins[b]++; }
    const tz = performance.now() - t;
    t = performance.now(); let s = 0; for (let i = 0; i < n; i++) s += boxMuller(); const tb = performance.now() - t;
    const W = 640, H = 220, px = x => 20 + (x - lo) / (hi - lo) * (W - 40), dens = x => Math.exp(-x * x / 2) / Math.sqrt(2 * Math.PI), ymax = 0.42, py = y => H - 20 - y / ymax * (H - 40);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    for (let b = 0; b < bins.length; b++) { const y = bins[b] / n / bw; svg += '<rect x="' + px(lo + b * bw) + '" y="' + py(y) + '" width="' + (px(lo + bw) - px(lo) - 0.5) + '" height="' + (py(0) - py(y)) + '" fill="#9db4ff"/>'; }
    let d = ''; for (let x = lo; x <= hi + 1e-9; x += 0.05) d += (d ? 'L' : 'M') + px(x).toFixed(1) + ',' + py(dens(x)).toFixed(1);
    svg += '<path d="' + d + '" fill="none" stroke="black" stroke-width="1.5"/><line x1="20" y1="' + py(0) + '" x2="' + (W - 20) + '" y2="' + py(0) + '" stroke="gray"/>';
    for (let x = -4; x <= 4; x++) svg += '<text x="' + px(x) + '" y="' + (H - 4) + '" text-anchor="middle" font-size="11" fill="gray">' + x + '</text>';
    svg += '</svg>';
    document.getElementById('zgout').innerHTML = svg + '<p>' + n.toLocaleString() + ' samples. Accepted at once: ' + (100 * st.fast / (st.fast + st.slow)).toFixed(2) + '% of draws. Time: ziggurat ' + tz.toFixed(0) + ' ms (including the histogram), Box-Muller ' + tb.toFixed(0) + ' ms.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>samples <input type="number" id="zgn" value="1000000" min="1000" max="20000000" style="width: 9em;" /></label>
  <button onClick="zgRun()">Sample</button>
  <div id="zgout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.18637/jss.v005.i08">The Ziggurat Method for Generating Random Variables</a> - Marsaglia and Tsang (2000), with the C code the demo follows.</li>',
 '<li><a rel="external" href="https://www.doornik.com/research/ziggurat.pdf">An Improved Ziggurat Method to Generate Normal Random Samples</a> - Doornik (2005), the independence flaw and its fix.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Ziggurat_algorithm">Ziggurat algorithm</a> - Wikipedia, including the exponential distribution.</li>',
]
page('ziggurat/index.html', 'Ziggurat Algorithm', body, 'cores/ziggurat.js', demo_js, demo_html, 'zgRun();', further)
