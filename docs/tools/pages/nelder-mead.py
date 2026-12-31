import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Three friends are lost in the hills in thick fog, and they want to go down to the valley. They can't see the slope. Each of them only has a device that shows how high he is.</p>
<p>So they do this. The one who stands highest walks between the other two and out on the far side. Then whoever is highest now does the same. The three tumble down the slope without ever seeing it.</p>
<p>You have this problem more often than you think. You turn two knobs of a coffee machine and taste. You change three settings of a program and measure how long it takes. There is no formula for the slope. You can only try, and each try costs time.</p>
<p>John Nelder and Roger Mead published it in 1965. It is still what Python and MATLAB do if you ask them for a minimum and give them nothing but the function.</p>
<p>I like it because you can do it with a pencil on squared paper.</p>

<h3 id="three-steps">Three Steps Downhill</h3>
<p>The height at $(x, y)$ is $(x - 4)^2 + (y - 2)^2$. So the valley is at $(4, 2)$, but the friends don't know that. They stand at $(0, 0)$, $(1, 0)$ and $(0, 1)$, at the heights $20$, $13$ and $17$.</p>
<p>The first one is the highest. The point between the other two is $(0.5, 0.5)$. Through it and out the same way on the other side, he comes to $(1, 1)$. There the height is $10$. That is lower than everybody else, so he goes the same way once more, to $(1.5, 1.5)$, and that is $6.5$. So he stays there:</p>
<table class="steps">
<thead><tr><th>highest</th><th>height</th><th>goes to</th><th>height</th><th></th></tr></thead>
<tbody>
<tr><td>(0, 0)</td><td>20</td><td>(1.5, 1.5)</td><td class="result">6.5</td><td>twice as far</td></tr>
<tr><td>(0, 1)</td><td>17</td><td>(3.75, 0.25)</td><td class="result">3.1</td><td>twice as far</td></tr>
<tr><td>(1, 0)</td><td>13</td><td>(4.25, 1.75)</td><td class="result">0.1</td><td>once</td></tr>
</tbody>
</table>
<p>After three steps one of them is almost in the valley. In the third step he tried to go further, too. But there it went up again, so he took the first place.</p>

<h3 id="the-moves">The Five Moves</h3>
<p>Call the lowest one $B$, for best, the highest one $W$, for worst, and the third one $G$. Only $W$ moves:</p>
<img src="img/moves.svg" alt="five triangles with the corners B, G and W: the worst corner is flipped over the other two, flipped twice as far, moved half as far outside, moved half as far inside, or all corners move halfway towards B"/>
<p>What he does depends on how the flip turns out:</p>
<ul>
<li><b>Flip.</b> Go through the middle of the other two and out the same way on the far side. If that is neither the best nor bad, stay there.</li>
<li><b>Go further.</b> If the flip gave a new best, try twice as far. Take the better of the two.</li>
<li><b>Take half.</b> If the flip was bad, it went too far. Try half of the way, outside or inside.</li>
<li><b>Come together.</b> If even that is bad, all go halfway towards $B$.</li>
</ul>
<p>So the triangle gets long where the slope is even, and narrow in a gorge. At the bottom it gets smaller and smaller. When it is tiny, stop.</p>
<p><b>It needs few tries.</b> Most steps cost one or two. Only when all come together do you have to measure everybody again.</p>
<p><b>With three knobs you need four friends</b>, and with ten knobs eleven. The rules stay the same.</p>

<h3 id="when-it-fails">When It Goes Wrong</h3>
<p>There is no promise that they find the valley. Usually they do. But Ken McKinnon found a perfectly smooth hill in 1998 on which they don't. The friends take half again and again, always on the inside. They come closer and closer together at a place where it still goes down. There they stop.</p>
<p>In our test the triangle ended with a width of four millionths, at the height $0$. The real valley was at $-0.25$, half a step away.</p>
<p><b>So begin again.</b> When they stop, put a new large triangle around the place and run once more. If they come back to the same place, you can trust it more.</p>
<p><b>They find a valley, not the deepest one.</b> If there is a deeper one behind the next hill, they never know. Begin at several places.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Count the knobs, and ask what a try costs:</p>
<ul>
<li><b>Two to about six knobs, and each try gives a number.</b> Take this one.</li>
<li><b>More knobs.</b> It gets slow. In our test it needed $138$ tries for two and $1{,}051$ for eight. Beyond ten take something else.</li>
<li><b>You know the slope</b>, because you have the formula or a library that works it out. Then use it. Programs that learn from data have millions of knobs and go straight down the slope.</li>
<li><b>Each try takes hours or costs money.</b> Take a method that builds a map from all tries so far and chooses the next one with care. Look for "Bayesian optimisation".</li>
<li><b>Many valleys.</b> Take <a href="../simulated-annealing/index.html">simulated annealing</a>, or begin at many places.</li>
</ul>
<p><b>Choose the first triangle well.</b> Its sides should be about as long as a sensible turn of each knob. If one knob goes from $0$ to $1$ and another from $0$ to $10{,}000$, bring them to the same scale first.</p>
<p><b>Limits.</b> If a knob mustn't go below zero, say that such places are infinitely high. Then nobody stays there.</p>
<p>In books the triangle is called a simplex. It has nothing to do with the <a href="../simplex/index.html">simplex method</a> for linear programs.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>downhill(height, corners) {
  repeat until the corners are close together {
    sort the corners, B lowest, W highest,
      G the second highest
    c <- the middle of all corners except W
    r <- c + (c - W)                 # flip
    if height(r) &lt; height(B) {
      e <- c + 2 * (c - W)           # go further
      W <- the lower of e and r
    } else if height(r) &lt; height(G) {
      W <- r
    } else {
      if height(r) &lt; height(W):
        k <- halfway from c to r
      else:
        k <- halfway from c to W
      if height(k) &lt; height(W) and
         height(k) &lt; height(r): W <- k
      else: every corner goes halfway to B
    }
  }
  return B
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is a famous difficult valley. It is long, narrow and bent, and the lowest place is at $(1, 1)$. Dark is low. Go step by step and watch the triangle find its way round the corner.</p>
'''
demo_js = ESC + r'''

let nmTrace = [], nmK = 0, nmRes = null;
const NM_X0 = -2, NM_X1 = 2, NM_Y0 = -1, NM_Y1 = 3, NM_W = 480, NM_H = 360;
const nmX = x => (x - NM_X0) / (NM_X1 - NM_X0) * NM_W, nmY = y => NM_H - (y - NM_Y0) / (NM_Y1 - NM_Y0) * NM_H;
let nmBg = '';
function nmBackground() {
    const n = 48, m = 36; let s = '';
    for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) {
        const x = NM_X0 + (i + 0.5) * (NM_X1 - NM_X0) / n, y = NM_Y1 - (j + 0.5) * (NM_Y1 - NM_Y0) / m, v = Math.log10(1 + rosenbrock([x, y])), g = Math.max(0, Math.min(255, Math.round(255 - v * 70)));
        s += '<rect x="' + (i * NM_W / n).toFixed(1) + '" y="' + (j * NM_H / m).toFixed(1) + '" width="' + (NM_W / n + 0.5).toFixed(1) + '" height="' + (NM_H / m + 0.5).toFixed(1) + '" fill="rgb(' + Math.round(255 - (255 - g) * 0.6) + ',' + Math.round(255 - (255 - g) * 0.5) + ',255)"/>';
    }
    nmBg = s + '<circle cx="' + nmX(1) + '" cy="' + nmY(1) + '" r="4" fill="darkgreen"/>';
}
function nmStart(x0) { nmTrace = []; nmRes = nelderMead(rosenbrock, x0, { step: 0.5, tol: 1e-14, trace: nmTrace }); nmK = 0; nmDraw(); }
function nmStep(k) { nmK = Math.min(nmTrace.length - 1, nmK + k); nmDraw(); }
function nmDraw() {
    if (!nmBg) nmBackground();
    const S = nmTrace[nmK];
    let svg = '<svg viewBox="0 0 ' + NM_W + ' ' + NM_H + '" width="' + NM_W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" aria-label="the simplex on the Rosenbrock function">' + nmBg;
    nmTrace.slice(0, nmK + 1).forEach((T, k) => { const b = T[0]; svg += '<circle cx="' + nmX(b[0]).toFixed(1) + '" cy="' + nmY(b[1]).toFixed(1) + '" r="1.5" fill="#d63031"/>'; });
    svg += '<polygon points="' + S.map(p => nmX(p[0]).toFixed(1) + ',' + nmY(p[1]).toFixed(1)).join(' ') + '" fill="#2962ff" fill-opacity="0.25" stroke="#2962ff" stroke-width="2"/>';
    document.getElementById('nmfig').innerHTML = svg + '</svg>';
    const b = S[0];
    document.getElementById('nmnote').textContent = 'Step ' + nmK + ' of ' + (nmTrace.length - 1) + '. The lowest corner is at (' + b[0].toFixed(4) + ', ' + b[1].toFixed(4) + '), height ' + rosenbrock(b).toExponential(2) + '. The whole way took ' + nmRes.evals + ' tries.';
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="nmStart([-1.2, 1])">Usual start</button> <button onClick="nmStart([Math.random() * 4 - 2, Math.random() * 4 - 1])">Random start</button>
  <button onClick="nmStep(1)">One step</button> <button onClick="nmStep(10)">10 steps</button> <button onClick="nmStep(1000)">To the end</button>
  <div id="nmfig"></div>
  <p id="nmnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1093/comjnl/7.4.308">A Simplex Method for Function Minimization</a> - Nelder and Mead (1965), The Computer Journal.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/S1052623496303482">Convergence of the Nelder-Mead Simplex Method to a Nonstationary Point</a> - McKinnon (1998), SIAM Journal on Optimization.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/S1052623496303470">Convergence Properties of the Nelder-Mead Simplex Method in Low Dimensions</a> - Lagarias, Reeds, Wright and Wright (1998), SIAM Journal on Optimization.</li>',
]
page('nelder-mead/index.html', 'Nelder-Mead Method', body, 'cores/nelder-mead.js', demo_js, demo_html, 'nmStart([-1.2, 1]); nmStep(25);', further)
