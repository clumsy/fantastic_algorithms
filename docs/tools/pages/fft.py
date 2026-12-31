import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Somebody plays three keys on a piano at once. A trained ear can tell you which ones. A microphone can't. It only writes down a long row of numbers, the pressure of the air at each moment, forty thousand of them in a second.</p>
<p>All three notes are in that row, mixed up. How do you get them out again?</p>
<p>The Fourier transform does it. It takes the row and tells you how strong each note is. And the <em>fast</em> Fourier transform does it so quickly that your phone can show it while you play.</p>
<p>Once you can do that, you can take out a hum, make the bass louder, or leave out what nobody hears. Wi-Fi works with it, and so do the machines in a hospital that look into your knee. It even multiplies very large numbers.</p>
<p>I like it because the trick behind the speed is only adding once and subtracting once.</p>

<h3 id="four-measurements">Four Measurements</h3>
<p>You have measured four times and got $6, 2, 2, 2$. Which waves are in there? With four numbers there are only a few possible patterns. A flat line, a slow wave that goes up and down once, and a fast one that goes up and down twice. The slow one may also begin a quarter later.</p>
<p>Hold each pattern against your numbers. Multiply place by place and add up:</p>
<table class="steps">
<thead><tr><th></th><th>pattern</th><th>with 6, 2, 2, 2</th><th>divide by</th><th>strength</th></tr></thead>
<tbody>
<tr><td>flat</td><td>1, 1, 1, 1</td><td>6 + 2 + 2 + 2 = 12</td><td>4</td><td class="result">3</td></tr>
<tr><td>slow</td><td>1, 0, −1, 0</td><td>6 − 2 = 4</td><td>2</td><td class="result">2</td></tr>
<tr><td>slow, later</td><td>0, 1, 0, −1</td><td>2 − 2 = 0</td><td>2</td><td class="result">0</td></tr>
<tr><td>fast</td><td>1, −1, 1, −1</td><td>6 − 2 + 2 − 2 = 4</td><td>4</td><td class="result">1</td></tr>
</tbody>
</table>
<p>You divide by what the pattern gives when you hold it against itself. The flat one has four ones, the slow one only two places that count.</p>
<p>So the row is $3$ times flat, $2$ times slow and once fast. Check it at the first place, $3 + 2 + 1 = 6$. And at the second, $3 + 0 - 1 = 2$. It is right everywhere.</p>
<p><b>Why does it work?</b> Two different patterns held against each other always give $0$. So each pattern only finds itself, and the others don't disturb it.</p>

<h3 id="adding-once-subtracting-once">Add Once, Subtract Once</h3>
<p>With a thousand measurements there are a thousand patterns, and each needs a thousand multiplications. That is a million. Is there a shorter way?</p>
<p>Take the four numbers apart. The first and the third are $6$ and $2$, the second and the fourth are $2$ and $2$. For each pair calculate the sum and the difference:</p>
<table class="steps">
<thead><tr><th></th><th>sum</th><th>difference</th></tr></thead>
<tbody>
<tr><td>first and third</td><td>6 + 2 = 8</td><td>6 − 2 = 4</td></tr>
<tr><td>second and fourth</td><td>2 + 2 = 4</td><td>2 − 2 = 0</td></tr>
</tbody>
</table>
<p>Now everything is there. Flat is $8 + 4 = 12$ and fast is $8 - 4 = 4$. The slow ones are the two differences, $4$ and $0$. The same results as above, but <b>each half was used twice, once with plus and once with minus.</b></p>
<p>With eight numbers you do it once more. First pairs, then fours, then eights. In this picture each crossing is one sum and one difference:</p>
<img src="img/butterfly.svg" alt="eight measurements on the left, eight waves on the right, and three rounds of crossing lines between them, first in pairs, then in fours, then in eights"/>
<p>Each time the row doubles you only need one more round. So a thousand numbers take ten rounds and not a thousand. For a million it is twenty.</p>
<p>In the larger rounds there is one small thing more. Before you add, the second half has to be turned a little, because its waves begin one place later. That is why books write it with complex numbers. They are arrows that you can turn.</p>

<h3 id="the-spectrum-of-a-signal">Finding a Note in the Noise</h3>
<p>Here are $256$ measurements. They look like nothing at all, since the noise is as loud as the notes. On the right you see how strong each wave is:</p>
<img src="img/spectrum.svg" alt="left, 256 measurements that look irregular; right, how strong each wave is, with two tall spikes at 20 and 45 waves above a low floor"/>
<p>Two of them stand out. One goes up and down $20$ times, the other $45$ times. Why does the noise disappear? A note fits its pattern at all $256$ places, so everything adds up. Noise fits as often as it doesn't, and mostly cancels.</p>
<p>If the measurements took one second, these are notes with $20$ and $45$ vibrations per second. If they took a tenth of a second, it is ten times as many.</p>

<h3 id="multiplying-large-numbers">Multiplying Large Numbers</h3>
<p>What does $12 \cdot 34$ have to do with waves? At school you multiply each digit by each other digit and add up what belongs in the same place. That gives $3$, $10$ and $8$, and after carrying it is $408$.</p>
<p>With waves it is shorter. Turn both rows of digits into waves. Multiply the strengths wave by wave, and turn the result back. The same three numbers come out. For two digits that is a detour. For a hundred thousand digits it takes a twentieth of a second instead of many seconds.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>There are several relatives, and each has its place:</p>
<ul>
<li><b>Sounds and measurements.</b> Take this one.</li>
<li><b>Making pictures and music smaller.</b> The <a href="../discrete-cosine-transform/index.html">cosine transform</a> is better there, because it has no jump at the edges.</li>
<li><b>Exact results with whole numbers.</b> Do the same on a clock, with the <a href="../number-theoretic-transform/index.html">number-theoretic transform</a>.</li>
<li><b>You want to know <em>when</em> something happened.</b> Waves go on for ever. Then <a href="../haar-wavelet/index.html">wavelets</a> are better, or you cut the sound into short pieces.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Measure at least twice for each wave.</b> If something vibrates faster than that, it looks like a slow wave that isn't there. You know it from films, where the wheels of a car seem to turn backwards.</p>
<p><b>A wave that doesn't fit.</b> If a note goes up and down $20.5$ times, it smears over its neighbours. Let the row fade in and out gently before you begin. That helps a lot. In the demo it is a tick box.</p>
<p><b>Only half of the result is new.</b> The upper half is the lower one in a mirror. For real measurements you can leave it out.</p>
<p><b>The length.</b> The halving works best with $1{,}024$ or $4{,}096$ numbers. Other lengths are possible too, but take several times as long.</p>
<p>James Cooley and John Tukey published the fast way in 1965. Later it turned out that Carl Friedrich Gauss had already used it in 1805, to calculate the orbits of asteroids. In books the strengths are the spectrum, and the crossing of a sum and a difference is a butterfly.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>waves(x) {              # as many as 1, 2, 4, 8, ...
  n <- the number of measurements in x
  if n = 1: return x
  E <- waves(x at the places 0, 2, 4, ...)
  O <- waves(x at the places 1, 3, 5, ...)
  for k in 0 .. n/2 - 1 {
    t <- O[k], turned by k/n of a full circle
    W[k]       <- E[k] + t
    W[k + n/2] <- E[k] - t
  }
  return W
}

# back again: turn the other way, divide by n

multiply(a, b) {             # two rows of digits
  A <- waves(a); B <- waves(b)     # filled up with 0
  return back(A[k] * B[k] for each k)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Put your own notes together. Each one has a strength and a number of waves, here $3$ with $20$ waves and $1$ with $45.5$. The page adds noise and finds them again. The second one doesn't fit, so tick the box and look at it again. Below that you can multiply two rows of numbers and race against the school method.</p>
'''
demo_js = ESC + r'''

function ffGrowth() {
    growthChart(document.getElementById('ffgrowth'), { sizes: [1000, 10000, 100000],
        make: n => [0, 1].map(() => Array.from({ length: n }, () => Math.floor(Math.random() * 10))),
        methods: [{ name: 'with waves', run: ([a, b]) => multiplyPoly(a, b), order: n => n * Math.log2(n) },
                  { name: 'the school way', run: ([a, b]) => { const c = new Array(a.length + b.length - 1).fill(0); for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) c[i + j] += a[i] * b[j]; return c; }, order: n => n * n }],
        same: (a, b) => a.length === b.length && a.every((x, i) => x === b[i]) });
}

function ffSpectrum() {
    const n = Math.max(8, Math.min(1 << 16, Math.floor(+document.getElementById('ffsn').value) || 8)), noise = Math.max(0, +document.getElementById('ffsnoise').value || 0), win = document.getElementById('ffswin').checked;
    const parts = document.getElementById('ffstones').value.split(',').map(s => s.trim().split(/\s+/).map(Number)).filter(p => p.length >= 2 && p.every(isFinite));
    let x = sines(n, parts.map(([a, f]) => [a, f, 0]), noise);
    if (win) x = x.map((v, t) => v * Math.sin(Math.PI * t / n) ** 2);
    const t0 = performance.now(), P = powerSpectrum(x), ms = performance.now() - t0, mag = P.map(Math.sqrt), top = Math.max(...mag, 1e-12);
    const W = 560, H = 160;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (H + 24) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    const step = Math.max(1, Math.floor(mag.length / W));
    for (let f = 0; f < mag.length; f += step) { let m = 0; for (let g = f; g < Math.min(mag.length, f + step); g++) m = Math.max(m, mag[g]); const x0 = 4 + (W - 8) * f / (mag.length - 1); svg += '<line x1="' + x0.toFixed(1) + '" x2="' + x0.toFixed(1) + '" y1="' + H + '" y2="' + (H - (H - 6) * m / top).toFixed(1) + '" stroke="blue"/>'; }
    svg += '<text x="4" y="' + (H + 18) + '" font-size="10" fill="gray">0</text><text x="' + (W - 4) + '" y="' + (H + 18) + '" font-size="10" fill="gray" text-anchor="end">' + (n >> 1) + '</text></svg>';
    const peaks = mag.map((v, f) => [v, f]).filter(([v, f]) => f > 0 && v > top / 4 && v >= (mag[f - 1] || 0) && v >= (mag[f + 1] || 0)).slice(0, 8).map(([v, f]) => f + (f === 1 ? ' wave' : ' waves') + ' with strength ' + (2 * v / n / (win ? 0.5 : 1)).toFixed(2));
    document.getElementById('ffsout').innerHTML = svg + '<p>' + n.toLocaleString('en-US') + ' measurements, done in ' + ms.toFixed(1) + ' ms. Found ' + (peaks.join(', ') || 'nothing') + '.' + (parts.some(([, f]) => f !== Math.round(f)) && !win ? ' One of the notes doesn\'t fit and smears over its neighbours. Try the tick box.' : '') + '</p>';
}
function ffRun() {
    const p = document.getElementById('ffp').value.split(/[\s,]+/).filter(Boolean).map(Number), q = document.getElementById('ffq').value.split(/[\s,]+/).filter(Boolean).map(Number);
    if (!p.length || !q.length || p.some(isNaN) || q.some(isNaN)) { document.getElementById('ffout').innerHTML = '<p>Write two rows of numbers.</p>'; return; }
    const r = multiplyPoly(p.map(Math.round), q.map(Math.round));
    const show = c => c.map((v, i) => v === 0 ? null : (v < 0 ? '− ' : '+ ') + (Math.abs(v) === 1 && i ? '' : Math.abs(v)) + (i ? 'x' + (i > 1 ? '<sup>' + i + '</sup>' : '') : '')).filter(Boolean).join(' ').replace(/^\+ /, '') || '0';
    document.getElementById('ffout').innerHTML = '<p>(' + show(p) + ') × (' + show(q) + ') = ' + show(r) + '</p><p>As a row: ' + r.join(', ') + '</p>';
}
function ffRace() {
    const n = parseInt(document.getElementById('ffn').value, 10), a = Array.from({ length: n }, () => Math.floor(Math.random() * 100)), b = Array.from({ length: n }, () => Math.floor(Math.random() * 100));
    let t = performance.now(); const r = multiplyPoly(a, b); const tf = performance.now() - t;
    t = performance.now(); const c = new Float64Array(2 * n - 1); for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) c[i + j] += a[i] * b[j]; const td = performance.now() - t;
    document.getElementById('ffout').innerHTML = '<p>Two rows of ' + n.toLocaleString() + ' numbers. With waves it took ' + tf.toFixed(1) + ' ms, the school way ' + td.toFixed(0) + ' ms. ' + (r.every((v, i) => v === c[i]) ? 'Both got the same.' : 'They differ (!).') + '</p>';
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>notes (strength and waves) <input id="ffstones" size="18" value="3 20, 1 45.5"/></label>
  <label>measurements <input id="ffsn" size="6" value="1000"/></label>
  <label>noise <input id="ffsnoise" size="3" value="1"/></label>
  <label><input type="checkbox" id="ffswin"/> fade in and out</label>
  <button onClick="ffSpectrum()">Find the notes</button>
  <div id="ffsout"></div>
  <label>multiply <input type="text" id="ffp" value="1 2 3" size="20" oninput="ffRun()" /></label>
  <label>by <input type="text" id="ffq" value="4 0 -1 1" size="20" oninput="ffRun()" /></label><br/>
  <label>race with numbers <select id="ffn"><option value="1024">1,024</option><option value="8192" selected>8,192</option><option value="32768">32,768</option></select></label>
  <button onClick="ffRace()">Race</button>
  <div id="ffout"></div>
  <p>The chart shows how long both take in your browser, for two rows of digits of three different lengths.</p>
  <div id="ffgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1090/S0025-5718-1965-0178586-1">An Algorithm for the Machine Calculation of Complex Fourier Series</a> - Cooley and Tukey (1965).</li>',
 '<li><a href="../karatsuba/index.html">Karatsuba Multiplication</a> - the first step below $n^2$.</li>',
]
page('fft/index.html', 'Fast Fourier Transform', body, 'cores/fft.js', demo_js, demo_html, 'ffSpectrum(); ffRun(); ffGrowth();', further)
