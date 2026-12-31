import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A ship is lost in the fog. All you get every hour is a rough distance from it to the lighthouse. Where is it?</p>
<p>Put a thousand toy ships on a map, all over the place. Each of them is a guess. Let every toy sail as the real ship might be sailing. When a measurement comes, <b>take away the toys that don't fit it, and put copies of the good ones in their place</b>. After a few hours all of them crowd around one spot. There is your ship.</p>
<p>In this way a vacuum cleaner finds out in which corner of the flat it is, and a car knows on which lane it is driving. A camera follows a face like that, even if somebody walks through the picture.</p>
<p>I like it because nobody has to calculate where the ship is. You let the bad guesses die out.</p>

<h3 id="four-toy-ships">Four Toy Ships</h3>
<p>To keep it simple, the ship sails straight away from the lighthouse, about 3 kilometres an hour. We have four toys. They stand at 2, 5, 8 and 12 kilometres. Now the first measurement comes, about 7 kilometres. It may be off by 2 or so.</p>
<p>How well does each of them fit? The closer to 7, the better. We share out a hundred percent among them. Then we make four new ones, as many of each as it deserves:</p>
<table class="steps">
<thead><tr><th>toy at</th><th>2</th><th>5</th><th>8</th><th>12</th></tr></thead>
<tbody>
<tr><td>fits</td><td>3 %</td><td>38 %</td><td>56 %</td><td>3 %</td></tr>
<tr><td>new ones</td><td>0</td><td class="result">2</td><td class="result">2</td><td>0</td></tr>
</tbody>
</table>
<p>So now two stand at 5 and two at 8. The ones at 2 and at 12 are gone.</p>
<p>An hour passes. Each of them sails about 3 kilometres, but not all exactly the same. That is important, because otherwise the copies would stay on the same spot for ever. Say they get to 7, 9, 11 and 12. Then the lighthouse says "about 10":</p>
<table class="steps">
<thead><tr><th>toy at</th><th>7</th><th>9</th><th>11</th><th>12</th></tr></thead>
<tbody>
<tr><td>fits</td><td>12 %</td><td>33 %</td><td>33 %</td><td>22 %</td></tr>
</tbody>
</table>
<p>Where is the ship? Take the average, and let those that fit better count for more. That makes $0.12 \cdot 7 + 0.33 \cdot 9 + 0.33 \cdot 11 + 0.22 \cdot 12 \approx 10.1$. Then again you make four new ones, and so on.</p>

<h3 id="predict-weight-resample">Always the Same Three Steps</h3>
<p>Each hour it goes like this:</p>
<ul>
<li><b>Sail on.</b> Move every toy as the real ship might have moved, with a little chance in it.</li>
<li><b>Compare.</b> How well does each of them fit the measurement?</li>
<li><b>Copy.</b> Put new ones in place of the old, many of the good ones and few or none of the bad ones.</li>
</ul>
<p>On a real map with a thousand toys it looks like this. Three lighthouses measure the distance:</p>
<img src="img/run.svg" alt="the same map three times with three lighthouses as squares and a black ship; at the start the toy ships are spread all over it; after one measurement they form a cloud around the ship; after eight it is small and dense"/>
<p>Why do you copy at all? You could also keep every toy and only write down how well it has fitted so far. But after ten hours a single one would have nearly everything, and the other 999 would be sailing around for nothing. If you copy, they are always where it matters.</p>

<h3 id="two-places">When Two Places Fit</h3>
<p>With only two lighthouses there are often two places that have the same distances. Then the toys form two groups. That isn't a mistake. It is just what you know. As soon as the ship turns or another measurement comes, one of the groups dies out.</p>
<p>But be careful with the average then. It lies in the middle between the two groups, and that is the one place where the ship certainly isn't.</p>

<h3 id="resampling-and-degeneracy">How Do You Copy Fairly?</h3>
<p>You could spin a wheel of fortune for each new toy, with a field for every old one, as large as it fits. But chance might then forget a good one. It is better to spin only once, with <b>as many hands on the wheel as you need toys</b>, all at the same distance from each other. Whoever has 56 percent then gets two or three of four, and never none.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what the movement and the measurement are like:</p>
<ul>
<li><b>Things move in bends, and it may be here or there.</b> Take this.</li>
<li><b>Everything runs straight, and mistakes are small and even.</b> Then the Kalman filter is exact, and it needs only a few numbers instead of a thousand toys. That is how most navigation works.</li>
<li><b>Only a few places are possible, such as the rooms of a flat.</b> Then write down for each room how likely it is, and work that out exactly.</li>
<li><b>Nothing moves, and you have a lot of time.</b> Then a <a href="../metropolis-hastings/index.html">walk that prefers good places</a> is better.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't take too few.</b> If at the start no toy is near the ship, none will ever get there. In a large area you need many.</p>
<p><b>Give them enough freedom.</b> If all sail exactly alike, soon there are only copies of a single one. Then the cloud can't follow when the ship turns.</p>
<p><b>A very exact measurement can do harm.</b> If hardly any toy fits it, all are taken away but one. It helps to pretend that it is a little less exact.</p>
<p><b>Many quantities at once.</b> For position and speed a thousand are enough. For ten quantities even a million may be too few.</p>
<p>Neil Gordon, David Salmond and Adrian Smith published it in 1993. In books the toy ships are called particles.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>follow(measurements, N) {
  toys <- N places, spread all over the map
  for each measurement {
    for each toy: let it sail on, with some chance
    for each toy: fit <- how likely is this
                         measurement if it is here
    share out 100 percent according to fit
    say the average of the toys, weighted by fit
    toys <- N new ones, copied according to fit
  }
}

copy(toys, fit, N) {
  put the toys on a wheel, each as wide as its fit
  spin once
  N hands at equal distances show whom to copy
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>The black ship sails around, and three lighthouses measure how far away it is, but only roughly. The grey dots are the toys. Go on step by step and watch them. The blue ring is what they think. Then switch off the third lighthouse. Can you see two groups?</p>
'''
demo_js = ESC + r'''

let pfS = null, pfTimer = null;
const PF_BEACONS = [[60, 50], [360, 60], [210, 270]], PF_SIGMA = 12;
function pfTruth(t) { return [210 + 120 * Math.cos(t / 9) + 20 * Math.sin(t / 3), 160 + 80 * Math.sin(2 * t / 9)]; }
function pfReset() {
    if (pfTimer) { clearInterval(pfTimer); pfTimer = null; document.getElementById('pfplay').textContent = 'Play'; }
    const N = +document.getElementById('pfn').value;
    pfS = { t: 0, N, xs: Array.from({ length: N }, () => [Math.random() * 420, Math.random() * 320, 0, 0]), ess: N, err: null, beacons: document.getElementById('pf3').checked ? 3 : 2, trail: [] };
    pfDraw();
}
function pfStep() {
    const S = pfS;
    S.t++;
    const truth = pfTruth(S.t), B = PF_BEACONS.slice(0, S.beacons);
    const y = B.map(([bx, by]) => Math.hypot(truth[0] - bx, truth[1] - by) + PF_SIGMA * gauss());
    // predict: constant velocity with random accelerations; weight: Gaussian range errors
    S.xs = S.xs.map(([x, yy, vx, vy]) => { const ax = 2.5 * gauss(), ay = 2.5 * gauss(); return [x + vx + ax, yy + vy + ay, vx + ax, vy + ay]; });
    const lw = S.xs.map(([x, yy]) => B.reduce((l, [bx, by], k) => l - 0.5 * ((Math.hypot(x - bx, yy - by) - y[k]) / PF_SIGMA) ** 2, 0));
    const top = Math.max(...lw); let w = lw.map(l => Math.exp(l - top)); const Z = w.reduce((a, b) => a + b, 0); w = w.map(v => v / Z);
    const mx = S.xs.reduce((m, p, i) => m + w[i] * p[0], 0), my = S.xs.reduce((m, p, i) => m + w[i] * p[1], 0);
    S.ess = 1 / w.reduce((a, b) => a + b * b, 0);
    S.err = Math.hypot(mx - truth[0], my - truth[1]);
    S.est = [mx, my]; S.y = y;
    S.trail.push(truth); if (S.trail.length > 40) S.trail.shift();
    S.shown = S.xs.slice();
    S.xs = systematicResample(w, S.N).map(i => S.xs[i].slice());
    pfDraw();
}
function pfDraw() {
    const S = pfS, truth = pfTruth(S.t), B = PF_BEACONS.slice(0, S.beacons);
    let svg = '<svg viewBox="0 0 420 320" width="420" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    svg += '<rect x="0" y="0" width="420" height="320" fill="none" stroke="gray" stroke-opacity="0.4"/>';
    if (S.y) B.forEach(([bx, by], k) => svg += '<circle cx="' + bx + '" cy="' + by + '" r="' + Math.max(0, S.y[k]).toFixed(1) + '" fill="none" stroke="teal" stroke-opacity="0.35"/>');
    (S.shown || S.xs).forEach(([x, y]) => svg += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="1.4" fill="gray" fill-opacity="0.55"/>');
    if (S.trail.length > 1) svg += '<path d="' + S.trail.map((p, i) => (i ? 'L' : 'M') + p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ') + '" fill="none" stroke="currentColor" stroke-opacity="0.3"/>';
    B.forEach(([bx, by]) => svg += '<rect x="' + (bx - 6) + '" y="' + (by - 6) + '" width="12" height="12" fill="teal"/>');
    svg += '<circle cx="' + truth[0].toFixed(1) + '" cy="' + truth[1].toFixed(1) + '" r="6" fill="currentColor"/>';
    if (S.est) svg += '<circle cx="' + S.est[0].toFixed(1) + '" cy="' + S.est[1].toFixed(1) + '" r="7" fill="none" stroke="blue" stroke-width="2.5"/>';
    document.getElementById('pffig').innerHTML = svg + '</svg>';
    document.getElementById('pfnote').textContent = (S.t === 0 ? '' : S.t === 1 ? 'One measurement so far. ' : S.t + ' measurements so far. ') +
        (S.err === null ? 'Nothing has been measured yet, so ' + S.N.toLocaleString('en-US') + ' toys stand all over the map.' : 'The blue ring is ' + S.err.toFixed(1) + ' away from the ship. The circles are the distances that were measured. About ' + S.ess.toFixed(0) + ' of the ' + S.N.toLocaleString('en-US') + ' toys fitted well.');
}
function pfPlay() {
    if (pfTimer) { clearInterval(pfTimer); pfTimer = null; document.getElementById('pfplay').textContent = 'Play'; return; }
    pfTimer = setInterval(pfStep, 120); document.getElementById('pfplay').textContent = 'Pause';
}
'''
demo_html = r'''
<div id="demo">
  <label>toy ships <select id="pfn" onchange="pfReset()"><option>200</option><option selected>1000</option><option>5000</option></select></label>
  <label><input type="checkbox" id="pf3" checked onchange="pfReset()"/> third lighthouse</label>
  <button onClick="pfStep()">One measurement</button>
  <button id="pfplay" onClick="pfPlay()">Play</button>
  <button onClick="pfReset()">Start again</button>
  <div id="pffig"></div>
  <p id="pfnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1049/ip-f-2.1993.0015">Novel Approach to Nonlinear/Non-Gaussian Bayesian State Estimation</a> - Gordon, Salmond and Smith (1993).</li>',
 '<li>Probabilistic Robotics - Thrun, Burgard and Fox (2005), with Monte Carlo localisation.</li>',
]
page('particle-filter/index.html', 'Particle Filter', body, 'cores/particle-filter.js', demo_js, demo_html, 'pfReset();', further)
