import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Instead of "$10$ and $4$" you can say "$7$, give or take $3$". It is the same information. From $7$ and $3$ you get $10$ and $4$ back at once.</p>
<p>That doesn't save anything yet. But suppose that two neighbours are equal, such as $6$ and $6$. Then you say "$6$, give or take $0$", and nobody needs to write down the $0$.</p>
<p>Do this with all pairs of a long list, then with the averages, and then again. In the end only a few numbers are left. The rest are zeros.</p>
<p>The FBI stores its fingerprints in a similar way, and digital cinemas get their films like this. It also takes the noise out of a measurement without washing out the sharp edges.</p>
<p>Alfréd Haar wrote it down in 1910, long before there was anything to compress.</p>
<p>I like it because you could invent it on a napkin, and it still does things that much heavier methods can't.</p>

<h3 id="averages-and-differences">Eight Numbers</h3>
<p>Here are eight numbers. Take them in pairs. Write all the averages first, in blue, and then what you have to give or take, in orange. Do the same with the blue ones, until only one is left:</p>
<img src="img/levels.svg" alt="the numbers 6, 6, 6, 6, 1, 1, 10, 4 and three rounds; round 1 gives the averages 6, 6, 1, 7 and the differences 0, 0, 0, 3; round 2 gives 6, 4 and 0, minus 3; round 3 gives 5 and 1; the zeros are grey"/>
<p>Look at the last pair, $10$ and $4$. It becomes $7$ and $3$. In the second round $1$ and $7$ become $4$, give or take $-3$. The minus says that the first of the two was the smaller one.</p>
<p>At the end you have $5, 1, 0, -3, 0, 0, 0, 3$. <b>Four of the eight are zero.</b> And $5$ is the average of all eight numbers.</p>
<p><b>To go back</b>, do it in reverse. $5$, give or take $1$, is $6$ and $4$. $6$, give or take $0$, is $6$ and $6$. $4$, give or take $-3$, is $1$ and $7$. And so on.</p>
<p><b>It is quick.</b> The first round has four pairs, the next two, then one. For a million numbers that is a million small steps in all.</p>

<h3 id="edges-and-noise">Flat Pieces and Jumps</h3>
<p>When is a difference zero? When the two halves have the same average. So wherever the list is flat, you get only zeros. A jump is noticed only by the pairs that it lies in, and that is one in each round.</p>
<p>So a list of $256$ numbers with four jumps needs only $23$ numbers. From these you get everything back, exactly.</p>
<p>With <a href="../discrete-cosine-transform/index.html">cosine waves</a> it is different. A wave runs through the whole list. To make one sharp jump, all waves have to help. If you keep only $23$ of them, you see ripples next to every jump.</p>

<h3 id="noise">Taking Out Noise</h3>
<p>Suppose that your list comes from a cheap sensor, and every number is a little off. Then the zeros are no longer exactly zero. But they are still small.</p>
<p>Noise is spread thinly over all the numbers. A real jump sits in a few large ones. So the recipe is simple:</p>
<ol>
<li>Take the averages and differences as above.</li>
<li>Set every small difference to zero.</li>
<li>Go back.</li>
</ol>
<p>The jumps stay sharp, and most of the noise is gone. In our test the error fell from $1.98$ to $0.38$. If you simply average neighbours, you lose the noise too, but every jump becomes a slope.</p>
<p><b>How small is small?</b> David Donoho and Iain Johnstone worked that out in 1994. For $256$ numbers, take $3.3$ times the usual size of the noise. Pure noise hardly ever gets that far.</p>

<h3 id="images-and-smoother-wavelets">Pictures</h3>
<p>In a picture, do one round along the rows and then one along the columns. You get a small copy of the picture and three pictures with what is missing. They show upright edges, level edges and corners. Most of them is black. Then go on with the small copy.</p>
<p><b>This is also practical while a page loads.</b> First comes the small copy, and then the details, one after the other. The picture gets sharper and sharper.</p>
<p><b>If you throw away too much, you see squares.</b> Haar's method knows only flat pieces. So real programs take a longer mixture of neighbours, which Ingrid Daubechies found in 1988. It works in the same way, but it is smoother. The picture format JPEG 2000 is built on that.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Look at what your list is made of:</p>
<ul>
<li><b>Flat pieces and sharp jumps</b>, such as switches, stairs or drawings. Take this one.</li>
<li><b>Tones and waves</b>, such as music. Take the <a href="../fft/index.html">Fourier transform</a>.</li>
<li><b>Photos.</b> Most programs take the <a href="../discrete-cosine-transform/index.html">cosine transform</a> on small squares, because every browser knows it.</li>
</ul>
<p><b>The length must be $2, 4, 8, 16$ and so on.</b> If it isn't, repeat the last number until it fits.</p>
<p><b>Where the jump lies matters.</b> If it falls between two pairs, you need fewer numbers than if it splits one. So the same list, moved by one place, can look quite different.</p>
<p>In books each difference belongs to a wavelet, a short wave at one place. To make all the numbers comparable, programs divide by $\sqrt 2$ and not by $2$. Then the squares of the numbers add up to the same as before.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>forward(x) {              # its length is a power of 2
  n <- length of x
  while n > 1 {
    for each pair (a, b) in x[0 .. n-1] {
      put (a + b) / 2 into averages
      put (a - b) / 2 into differences
    }
    x[0 .. n-1] <- averages, differences
    n <- n / 2
  }
}

back(x) {
  n <- 2
  while n &lt;= length of x {
    for each average m with its difference d:
      put m + d, m - d into y
    x[0 .. n-1] <- y
    n <- 2 * n
  }
}

clean(x, limit):
  forward, set all differences below limit to 0, back
</code></pre>

<h3 id="demo">Demo</h3>
<p>The dashed line has a few jumps. The grey one is the same with noise, and that is all the program gets. Move the slider to keep only the largest numbers, or let it find the limit itself. The blue line is what comes back.</p>
'''
demo_js = ESC + r'''

let hwClean = [], hwNoisy = [], hwSigma = 2;
function hwNew() {
    const N = 256; hwClean = []; let v = 0;
    for (let i = 0; i < N; i++) { if (i === 0 || Math.random() < 0.025) v = Math.round(Math.random() * 30 - 10); hwClean.push(v); }
    hwNoisy = hwClean.map(x => { let u = 0; while (u === 0) u = Math.random(); return x + hwSigma * Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * Math.random()); });
    hwRun();
}
function hwRun(mode) {
    const k = Number(document.getElementById('hwk').value), out = mode === 'denoise' ? denoise(hwNoisy, hwSigma) : ihaar(keepLargest(haar(hwNoisy), k));
    const N = hwClean.length, W = 480, H = 200, lo = Math.min(...hwNoisy) - 2, hi = Math.max(...hwNoisy) + 2, X = i => 10 + i * (W - 20) / (N - 1), Y = v => H - 10 - (v - lo) / (hi - lo) * (H - 20);
    const line = (a, col, w, dash) => '<polyline points="' + a.map((v, i) => X(i).toFixed(1) + ',' + Y(v).toFixed(1)).join(' ') + '" fill="none" stroke="' + col + '" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="5,3"' : '') + '/>';
    document.getElementById('hwfig').innerHTML = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg">' + line(hwNoisy, '#bbbbbb', 1) + line(hwClean, 'currentColor', 1.2, true) + line(out, '#2962ff', 2) + '</svg>';
    const rms = (a, b) => Math.sqrt(a.reduce((s, v, i) => s + (v - b[i]) ** 2, 0) / a.length), kept = mode === 'denoise' ? haar(out).filter(v => Math.abs(v) > 1e-9).length : k;
    document.getElementById('hwnote').textContent = (mode === 'denoise' ? 'All below ' + (hwSigma * Math.sqrt(2 * Math.log(N))).toFixed(2) + ' set to zero: ' : 'The largest ') + kept + ' of ' + N + ' numbers kept. The blue line is ' + rms(out, hwClean).toFixed(2) + ' away from the dashed one. The grey line was ' + rms(hwNoisy, hwClean).toFixed(2) + ' away.';
}
'''
demo_html = r'''
<div id="demo">
  keep <input id="hwk" type="range" min="1" max="256" value="24" oninput="hwRun()"/> numbers
  <button onClick="hwRun('denoise')">Take out the noise</button> <button onClick="hwNew()">New line</button>
  <div id="hwfig"></div>
  <p id="hwnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01456326">Zur Theorie der orthogonalen Funktionensysteme</a> - Haar (1910), Mathematische Annalen.</li>',
 '<li><a rel="external" href="https://doi.org/10.1093/biomet/81.3.425">Ideal Spatial Adaptation by Wavelet Shrinkage</a> - Donoho and Johnstone (1994), Biometrika.</li>',
 '<li><a rel="external" href="https://doi.org/10.1002/cpa.3160410705">Orthonormal Bases of Compactly Supported Wavelets</a> - Daubechies (1988), Communications on Pure and Applied Mathematics.</li>',
]
page('haar-wavelet/index.html', 'Haar Wavelet Transform', body, 'cores/haar-wavelet.js', demo_js, demo_html, 'hwNew();', further)
