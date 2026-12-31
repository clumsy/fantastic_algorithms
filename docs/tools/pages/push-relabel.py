import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Water comes from a spring and runs through pipes and basins to the sea. Each pipe lets only so much through. How much can arrive at the sea at most?</p>
<p>Most methods for this look for a whole way from the spring to the sea, then for another one, and so on. But water doesn't do that. A drop has no map. It only looks <b>whether it goes downhill right here</b>, and it gets to the sea all the same.</p>
<p>That can be made into a method. Let in as much as the pipes at the spring can take. Wherever water stands and can't get on, you raise the basin a little. What can get to the sea will get there, and the rest runs back to the spring in the end.</p>
<p>It is used to cut people out of photos, to share out goods and to plan networks. For really large networks it is one of the quickest ways.</p>
<p>I like it because nobody has to see the whole network. Each basin minds only its own business.</p>

<h3 id="one-basin">One Basin</h3>
<p>The smallest case has a spring S, a basin A and the sea T. From S to A up to 5 litres a second can flow, and from A to T up to 3. The spring is high up, at height 3. The basin and the sea are at 0.</p>
<p>Two rules are enough. <b>Water runs only to a neighbour that is exactly one step lower.</b> And if there is water in the basin but no such neighbour, raise the basin until there is one:</p>
<table class="steps words">
<thead><tr><th>what happens</th><th>height of A</th><th>water in A</th></tr></thead>
<tbody>
<tr><td>the spring lets out 5</td><td>0</td><td>5</td></tr>
<tr><td>no way down, so raise A</td><td>1</td><td>5</td></tr>
<tr><td>3 run to the sea, then the pipe is full</td><td>1</td><td>2</td></tr>
<tr><td>the only way left is back to S, so raise A above it</td><td>4</td><td>2</td></tr>
<tr><td>2 run back to the spring</td><td>4</td><td class="result">0</td></tr>
</tbody>
</table>
<p>No basin holds any water now, so you are done. Three litres have arrived, and it can't be more.</p>
<img src="img/heights.svg" alt="three pictures with steps from 0 to 4; first the spring stands at 3 and the basin with 5 litres at 0; then the basin is at 1 and 3 litres run down to the sea; in the end the basin is at 4 and 2 litres run back to the spring"/>
<p>The way back is important. A pipe that carries 5 can also give back up to 5. That simply means that less comes through it from then on.</p>

<h3 id="preflows-and-heights">With Many Basins</h3>
<p>With a large network it is just the same. Take any basin in which water stands. If there is a pipe with room to a neighbour one step lower, let run what fits. If there is none, raise the basin one step above its lowest neighbour that it still has a pipe to.</p>
<p>The spring stands as high as there are places in all. For six places that is 6. And because water only ever runs down a single step, no pipe with room is ever steep.</p>

<h3 id="why-it-is-right">Why Is the Result the Largest?</h3>
<p>Suppose there were a way with room from the spring to the sea after all. Such a way goes through each place at most once. With six places it has at most five pipes, and on each it goes down at most one step. But the spring is at height 6 and the sea at 0. So five steps are too few. <b>There can't be such a way.</b></p>
<p>And if there is no way with room left, nothing more can get through. That is the same reason as for <a href="../dinic/index.html">all the other methods</a>.</p>

<h3 id="bounds-and-heuristics">Two Tricks That Make It Quick</h3>
<p>As it stands, a lot of time is lost at the end. Water that can't get to the sea any more is raised step by step until it is above the spring. Two simple ideas help:</p>
<ul>
<li><b>Is there a gap?</b> If no basin stands at height 2 any more, everything above it is cut off from the sea. For nobody can go down two steps at once. So raise all of those above the spring at once.</li>
<li><b>Measure before you begin.</b> How many pipes is each basin away from the sea? Give it just that height at the start, and measure again now and then.</li>
</ul>
<p>With both of them hardly anything beats it on large networks.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how large the network is:</p>
<ul>
<li><b>Very large, with many pipes.</b> Take this, with the two tricks.</li>
<li><b>Of middle size.</b> Take <a href="../dinic/index.html">Dinic</a>. It is easier to write and usually quick enough.</li>
<li><b>Helpers and jobs.</b> For that there is <a href="../hopcroft-karp/index.html">Hopcroft-Karp</a>.</li>
<li><b>The water also costs something on the way.</b> See <a href="../min-cost-flow/index.html">the cheapest flow</a>.</li>
<li><b>Where is the network weakest?</b> You get that for free. Look which places can still be reached from the spring over pipes with room. The pipes that lead out of this group are the weakest place.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Never raise it too far.</b> Only one step above the lowest neighbour that it can still reach. Otherwise the proof doesn't hold any more.</p>
<p><b>Don't forget the pipes backwards.</b> They too count as neighbours, as soon as something has flowed through.</p>
<p><b>In between there is too much water.</b> Only at the very end, when no basin holds anything, are the numbers at the pipes a real flow.</p>
<p><b>The order matters for the time.</b> The result is always the same. But if you always take the highest basin, or simply one after the other, it is quicker than choosing carelessly.</p>
<p>Andrew Goldberg and Robert Tarjan published it in 1988. Raising is called relabelling in books, and letting run is called pushing.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>flood(network, S, T) {
  height[S] <- the number of places
  height of all others <- 0
  let out of S as much as its pipes can take
  while water stands in some basin u {
    if there is a neighbour v, one step lower, and
       the pipe from u to v has room {
      let run: the water in u, or as much as fits
      (the way back gets as much room)
    } else
      height[u] <- 1 + the lowest neighbour to
                   which a pipe has room
  }
  return what has arrived in T
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the case with one basin. How high a place is drawn is its height, and the blue numbers are the water that stands there. Step through it. Then take the larger network and watch how the water finds its way. The dashed pipes at the end are the weakest place.</p>
'''
demo_js = ESC + r'''

const PR_CODE = ['the spring lets out as much as it can', 'let water run one step down', 'no way one step down: raise the basin', 'no basin holds water any more: done'];
let prPlayer = null, prG = null;
function prDraw(f) {
    const { n, E, X, names } = prG, maxH = Math.max(2 * n, ...f.h.filter(x => x < 4 * n)), Y = v => 270 - Math.min(f.h[v], maxH) * (250 / maxH);
    let svg = '<svg viewBox="0 0 480 300" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the places at their heights, and the pipes between them">';
    for (let k = 0; k <= maxH; k += Math.max(1, Math.floor(maxH / 6))) svg += '<line x1="20" y1="' + (270 - k * 250 / maxH) + '" x2="460" y2="' + (270 - k * 250 / maxH) + '" stroke="#999999" stroke-opacity="0.2"/><text x="12" y="' + (274 - k * 250 / maxH) + '" font-size="12" fill="gray">' + k + '</text>';
    E.forEach(([u, v, c], i) => {
        const x1 = X[u], y1 = Y(u), x2 = X[v], y2 = Y(v), L = Math.hypot(x2 - x1, y2 - y1) || 1, ux = (x2 - x1) / L, uy = (y2 - y1) / L, fl = f.flow[i], side = uy ? 24 : 12;
        const col = f.cut ? (f.cut[u] && !f.cut[v] ? 'darkorange' : fl ? 'blue' : '#999999') : fl === c ? 'darkorange' : fl ? 'blue' : '#999999';
        svg += '<line x1="' + (x1 + 12 * ux) + '" y1="' + (y1 + 12 * uy) + '" x2="' + (x2 - 12 * ux) + '" y2="' + (y2 - 12 * uy) + '" stroke="' + col + '" stroke-width="' + (fl ? 1.8 : 1) + '"' + (f.cut && f.cut[u] && !f.cut[v] ? ' stroke-dasharray="5,3"' : '') + '/>';
        svg += '<circle cx="' + (x2 - 13 * ux) + '" cy="' + (y2 - 13 * uy) + '" r="2.2" fill="' + col + '"/>';
        svg += '<text x="' + ((x1 + x2) / 2 + side * Math.abs(uy) + 2) + '" y="' + ((y1 + y2) / 2 - 11 * Math.abs(ux) + 3) + '" text-anchor="middle" font-size="12" fill="gray">' + fl + ' of ' + c + '</text>';
    });
    for (let v = 0; v < n; v++) {
        const hot = v === f.u;
        svg += '<circle cx="' + X[v] + '" cy="' + Y(v) + '" r="11" fill="' + (f.ex[v] > 0 && v !== 0 && v !== n - 1 ? '#dde6ff' : 'white') + '" stroke="' + (hot ? 'darkorange' : 'black') + '" stroke-width="' + (hot ? 2.5 : 1) + '"/><text x="' + X[v] + '" y="' + (Y(v) + 4) + '" text-anchor="middle" font-size="13">' + names[v] + '</text>';
        if (f.ex[v] > 0 && v !== 0 && v !== n - 1) svg += '<text x="' + (X[v] + 14) + '" y="' + (Y(v) - 9) + '" font-size="14" fill="blue">' + f.ex[v] + '</text>';
    }
    return svg + '</svg>';
}
function prLoad(g) {
    prG = g;
    const { n, E, names } = g, frames = [];
    let first = true;
    const res = pushRelabel(n, E, 0, n - 1, st => {
        if (st.kind === 'push') frames.push({ line: first && st.u === 0 ? 0 : 1, u: st.u, h: st.h, ex: st.ex, flow: st.flow, note: st.amount + (st.amount === 1 ? ' runs' : ' run') + ' from ' + names[st.u] + ' to ' + names[st.v] + '.' });
        else { first = false; frames.push({ line: 2, u: st.u, h: st.h, ex: st.ex, flow: st.flow, note: 'From ' + names[st.u] + ' there is no way one step down. Raise it from ' + st.from + ' to ' + st.h[st.u] + '.' }); }
        if (st.kind === 'push' && st.u !== 0) first = false;
    });
    const last = frames[frames.length - 1] || { h: new Array(n).fill(0), ex: new Array(n).fill(0), flow: E.map(() => 0) };
    const cutCap = E.reduce((a, [u, v, c]) => a + (res.sourceSide[u] && !res.sourceSide[v] ? c : 0), 0);
    frames.push({ line: 3, u: -1, h: last.h, ex: last.ex, flow: res.flow, cut: res.sourceSide, note: res.value + ' arrive in ' + names[n - 1] + ', and more is not possible. Water ran ' + res.pushes + ' times, and ' + res.relabels + (res.relabels === 1 ? ' time' : ' times') + ' a basin was raised. The dashed pipes together let through ' + cutCap + '.' });
    if (!prPlayer) prPlayer = new Player(document.getElementById('prplayer'), { code: PR_CODE, frames: [], draw: prDraw });
    prPlayer.load(frames);
    prPlayer.go(1e9);
}
function prSmall() { prLoad({ n: 3, names: ['S', 'A', 'T'], X: [80, 240, 400], E: [[0, 1, 5], [1, 2, 3]] }); }
function prExample() { prLoad({ n: 6, names: ['S', 'A', 'B', 'C', 'D', 'T'], X: [40, 140, 190, 300, 340, 440], E: [[0, 1, 10], [0, 2, 8], [1, 2, 5], [1, 3, 5], [2, 4, 10], [3, 2, 7], [3, 5, 8], [4, 3, 3], [4, 5, 6]] }); }
function prRandom() {
    const n = 8; let E;
    do {                                          // until some flow gets through
        E = [];
        for (let u = 0; u < n - 1; u++) for (let v = 1; v < n; v++) if (u !== v && v > u - 2 && Math.random() < 0.35) E.push([u, v, 1 + Math.floor(Math.random() * 12)]);
    } while (pushRelabel(n, E, 0, n - 1).value === 0);
    prLoad({ n, E, names: ['S', 'A', 'B', 'C', 'D', 'E', 'F', 'T'], X: Array.from({ length: n }, (_, i) => 40 + i * 400 / (n - 1)) });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <button onClick="prSmall()">One basin</button>
  <button onClick="prExample()">Four basins</button>
  <button onClick="prRandom()">Another network</button>
  <div id="prplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/48014.61051">A New Approach to the Maximum-Flow Problem</a> - Goldberg and Tarjan (1988).</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/PL00009180">On Implementing the Push-Relabel Method for the Maximum Flow Problem</a> - Cherkassky and Goldberg (1997), the heuristics that make it fast.</li>',
]
page('push-relabel/index.html', 'Push-Relabel Maximum Flow', body, 'cores/push-relabel.js', demo_js, demo_html, 'prSmall();', further)
