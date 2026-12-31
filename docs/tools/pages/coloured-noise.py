import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Record the hiss of an empty radio channel and play it at half speed. It sounds duller, because all the high tones have moved down. Now do the same with pink noise, and you hear no difference at all. How can that be? And what is
pink about it?</p>
<p>Noise has colours, and you can make all of them with a few dice. Some of them help people to fall asleep. Sound engineers test loudspeakers with them. And mountains, clouds and rivers in a computer game are made of the same
stuff.</p>
<p>The names come from light. White light has all the colours in it. Only brown isn't a colour. It is Robert Brown, who watched grains of pollen jiggle in 1827.</p>
<p>I like it because one number tells you how a random signal looks and sounds.</p>

<h3 id="with-dice">With Dice</h3>
<p><b>White: throw a die each time.</b> You get $3, 5, 2, 6, 1, 4, 4, 2$. No number knows anything of the one before.</p>
<p><b>Brown: take a step each time.</b> Toss a coin, and go one step up for heads and one down for tails. Now each value is the last one plus a little, so the line wanders slowly:</p>
<table class="steps">
<tbody>
<tr><td>coin</td><td>+1</td><td>−1</td><td>+1</td><td>+1</td><td>−1</td><td>+1</td><td>+1</td><td>−1</td></tr>
<tr><td>you are at</td><td>1</td><td>0</td><td>1</td><td>2</td><td>1</td><td>2</td><td>3</td><td>2</td></tr>
</tbody>
</table>
<p><b>Pink: take three dice.</b> Throw the first one each time, the second one every other time, and the third one only every fourth time. Always add up all three:</p>
<table class="steps">
<tbody>
<tr><td>first</td><td>3</td><td>5</td><td>2</td><td>6</td><td>1</td><td>4</td><td>4</td><td>2</td></tr>
<tr><td>second</td><td>4</td><td>4</td><td>1</td><td>1</td><td>5</td><td>5</td><td>3</td><td>3</td></tr>
<tr><td>third</td><td>2</td><td>2</td><td>2</td><td>2</td><td>6</td><td>6</td><td>6</td><td>6</td></tr>
<tr><td class="result">sum</td><td>9</td><td>11</td><td>5</td><td>9</td><td>12</td><td>15</td><td>13</td><td>11</td></tr>
</tbody>
</table>
<p>The first die makes it jump, and the third makes it drift. So pink is between white and brown.</p>

<h3 id="the-spectrum-as-a-fingerprint">What the Colour Means</h3>
<p>Every sound is made of slow and fast waves. The <a href="../fft/index.html">Fast Fourier Transform</a> tells you how strong each of them is. Now double the speed of a wave. How much of its power is left?</p>
<table class="steps">
<thead><tr><th>colour</th><th>power</th><th>sounds like</th></tr></thead>
<tbody>
<tr><td>white</td><td>the same</td><td>a radio</td></tr>
<tr><td>pink</td><td>half</td><td>rain</td></tr>
<tr><td>brown</td><td>a quarter</td><td>surf</td></tr>
<tr><td>violet</td><td>four times</td><td>a sharp hiss</td></tr>
</tbody>
</table>
<p>In general the power at the frequency $f$ is $1/f^\beta$, with $\beta = 0$ for white, $1$ for pink and $2$ for brown. If you draw both axes with powers of ten, each colour is a straight line, and $\beta$ is its slope:</p>
<img src="img/colours.svg" alt="four rows: white, pink, brown and violet noise, each as 512 samples and as a power spectrum on log-log axes drawn to the same scale; the spectra are straight lines of slope 0, -1, -2 and +2" style="display: block; width: 95%; margin: 2em auto;"/>
<p><b>That is why pink noise sounds the same at half speed.</b> From $100$ to $200$ hertz there are $100$ frequencies, and from $1{,}000$ to $2{,}000$ there are ten times as many, but each has only a tenth of the power. So every octave is equally loud, and an octave is
what you hear as the same step. If you move everything down by one octave, nothing changes.</p>

<h3 id="white-and-brown">Making White, Brown and Violet</h3>
<p><b>White</b> is a list of random numbers, one independent of the other.</p>
<p><b>Brown</b> is the running total of that. After $100$ steps you are about $10$ away from the start, and after $400$ about $20$. This is the same root as in <a href="../monte-carlo/index.html">Monte Carlo Estimation</a>.</p>
<p><b>Violet</b> is the opposite, the difference between each number and the one before.</p>
<p><b>Brown noise runs away.</b> The further it goes, the further it can be from $0$, and then your loudspeaker crackles. So pull it back a little with each step. Take $0.99$ of the last value and then add the new one. For the ear that is still
brown.</p>

<h3 id="pink">Making Pink</h3>
<p>Take $16$ dice and not three. Then the slowest changes only once in $65{,}536$ steps.</p>
<p><b>You needn't look at all of them each time.</b> Count the steps in binary. The number of zeros at the end tells you which die to throw. $12$ is $1100$, so it is the third one. In this way exactly one die changes with each step, and you only correct the sum. This is the
algorithm of Richard Voss and James McCartney.</p>
<p>Why is that pink? Each die is as strong as the others, and each is at home in its own octave. In the test the octaves differed by less than $10\%$.</p>

<h3 id="any-slope">Any Colour You Like</h3>
<p>You can also go the other way round. Decide how strong each wave is to be, give each a random start, and add them all up with the inverse Fourier transform. So you get every $\beta$, $1.5$ for example. But you have to make the whole piece at
once.</p>
<p><b>This is how landscapes are made.</b> The profile of a real mountain range has a $\beta$ of about $2$. With less it looks torn, and with more like gentle hills. <a href="../fractal-noise/index.html">Perlin Noise and Fractal Brownian Motion</a> and
<a href="../diamond-square/index.html">Diamond-Square Terrain</a> do the same in two dimensions.</p>
<p><b>Blue is for the eye.</b> In blue noise the slow waves are missing. Dots that are placed like this look even but not regular. <a href="../poisson-disk/index.html">Poisson Disk Sampling</a> makes such dots, and printers use them for grey areas.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't trust a single measurement.</b> If you look at one piece of white noise, its spectrum is wildly jagged and not flat at all. Take many pieces and average them.</p>
<p><b>Start quietly.</b> White and violet noise of the same power seem much louder than brown, because the ear is best at high tones.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>white(n)  = n random numbers
brown(n)  = running total of white(n)
violet(n) = differences of white(n + 1)

pink(n) {
  dice[0 .. 15] <- random
  sum <- the sum of all dice
  for i in 0 .. n - 1 {
    # die k is thrown every 2^(k + 1) steps
    k <- number of zeros at the end of i in binary
    sum <- sum - dice[k]
    dice[k] <- random
    sum <- sum + dice[k]
    output sum + random
  }
}

any_colour(n, beta) {
  for each frequency f {
    wave[f] <- strength f^(-beta / 2), random start
  }
  return the sum of all waves      # inverse FFT
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose a colour, look at it and listen to it. Start quietly, because white and violet noise are much harsher than brown.</p>
'''
demo_js = ESC + r'''

let cnCtx = null, cnSrc = null;
function cnMake(kind, n, rnd) {
    if (kind === 'white') return normalise(whiteNoise(n, rnd));
    if (kind === 'pink') return normalise(pinkVoss(n, 16, rnd));
    if (kind === 'brown') return normalise(brownNoise(n, rnd, 0.998));
    if (kind === 'violet') return normalise(violetNoise(n, rnd));
    return spectralNoise(n, +document.getElementById('cnbeta').value || 0, rnd);
}
function cnShow() {
    const kind = document.getElementById('cnkind').value, x = cnMake(kind, 1 << 16, Math.random), seg = 1024;
    const P = new Float64Array(seg / 2 + 1); let c = 0;
    for (let s = 0; s + seg <= x.length; s += seg / 2, c++) powerSpectrum(x.slice(s, s + seg).map((v, t) => v * Math.sin(Math.PI * t / seg) ** 2)).forEach((p, f) => { P[f] += p; });
    const beta = spectrumSlope(x), W = 560, H = 120, fx = v => (Math.abs(v) < 0.005 ? 0 : v).toFixed(2);
    const lo = Math.min(...x.slice(0, 800)), hi = Math.max(...x.slice(0, 800));
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (2 * H + 30) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    svg += '<path d="M' + x.slice(0, 800).map((v, t) => (W * t / 799).toFixed(1) + ',' + (H - 10 - (H - 20) * (v - lo) / (hi - lo)).toFixed(1)).join(' L') + '" fill="none" stroke="currentColor" stroke-width="0.8"/>';
    const lp = []; for (let f = 2; f <= seg / 2; f++) lp.push([Math.log10(f), Math.log10(P[f] / c)]);
    const mid = lp.reduce((a, p) => a + p[1], 0) / lp.length, ymin = mid - 3, ymax = mid + 3, x0 = Math.log10(2), x1 = Math.log10(seg / 2);   // a fixed 6 decades, so slopes compare between colours
    svg += '<rect x="0" y="' + (H + 10) + '" width="' + W + '" height="' + H + '" fill="none" stroke="gray" stroke-opacity="0.4"/>';
    svg += '<path d="M' + lp.map(([a, b]) => (W * (a - x0) / (x1 - x0)).toFixed(1) + ',' + Math.max(H + 12, Math.min(2 * H + 8, 2 * H + 5 - (H - 10) * (b - ymin) / (ymax - ymin))).toFixed(1)).join(' L') + '" fill="none" stroke="blue"/>';
    svg += '<g transform="translate(4,' + (2 * H + 24) + ')">' + /*text 10 gray start power against frequency, log-log, 6 decades high: white is flat, brown falls 4 decades*/'' + '</g></svg>';
    document.getElementById('cnfig').innerHTML = svg;
    document.getElementById('cnout').textContent = (kind === 'synth' ? 'Noise with β = ' + document.getElementById('cnbeta').value : kind[0].toUpperCase() + kind.slice(1) + ' noise') + ', 65,536 values. Measured β = ' + fx(beta) + '.';
}
function cnPlay() {
    cnStop();
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) { document.getElementById('cnout').textContent = 'This browser has no Web Audio.'; return; }
    cnCtx = cnCtx || new AC();
    const rate = cnCtx.sampleRate, n = 2 * rate, x = cnMake(document.getElementById('cnkind').value, n, Math.random), vol = +document.getElementById('cnvol').value;
    const buf = cnCtx.createBuffer(1, n, rate), ch = buf.getChannelData(0);
    for (let i = 0; i < n; i++) ch[i] = Math.max(-1, Math.min(1, x[i] * 0.25 * vol)) * Math.min(1, i / 2000, (n - i) / 2000);   // fade in and out
    cnSrc = cnCtx.createBufferSource(); cnSrc.buffer = buf; cnSrc.connect(cnCtx.destination); cnSrc.start();
}
function cnStop() { if (cnSrc) { try { cnSrc.stop(); } catch (e) { } cnSrc = null; } }
'''
demo_html = r'''
<div id="demo">
  <label>colour <select id="cnkind" onchange="cnShow()">
    <option value="white">white</option><option value="pink" selected>pink (16 dice)</option><option value="brown">brown</option><option value="violet">violet</option><option value="synth">any β</option>
  </select></label>
  <label>β <input id="cnbeta" size="3" value="1.5"/></label>
  <button onClick="cnShow()">Again</button>
  <button onClick="cnPlay()">Listen</button>
  <button onClick="cnStop()">Stop</button>
  <label>volume <input id="cnvol" type="range" min="0" max="1" step="0.05" value="0.3"/></label>
  <div id="cnfig"></div>
  <p id="cnout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1038/258317a0">1/f Noise in Music and Speech</a> - Voss and Clarke (1975), Nature.</li>',
 '<li>Mathematical Games: White and Brown Music, Fractal Curves and One-Over-f Fluctuations - Gardner (1978), Scientific American 238(4), with Voss\'s algorithm for pink noise.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/1010093">Fractional Brownian Motions, Fractional Noises and Applications</a> - Mandelbrot and Van Ness (1968).</li>',
]
page('coloured-noise/index.html', 'White, Pink and Brown Noise', body, 'cores/coloured-noise.js', demo_js, demo_html, 'cnShow();', further)
