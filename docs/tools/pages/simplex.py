import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A carpenter makes doors and windows. A door brings $3$ and a window $5$, in hundreds of euros. So should she make only windows?</p>
<p>She can't. She has only so much glass, so much wood and so many hours. If she makes as many windows as possible, the glass is gone, but some hours are left over. What mixture brings the most?</p>
<p>With two products you can draw the answer. A bakery with fifty kinds of bread can't, and an airline with ten thousand flights even less. But the idea is the same, and it has kept factories, airlines and armies running since the 1940s.</p>
<p>I like it because you never look at most of the possibilities. You only walk along the edge, always uphill, and suddenly you are at the top.</p>

<h3 id="vertices-and-edges">Doors and Windows</h3>
<p>For this week the carpenter has $4$ door frames, $12$ panes of glass and $18$ hours. A door needs one frame and three hours. A window needs two panes and two hours.</p>
<p>Every plan is a point in this picture, doors to the right and windows upwards. The plans she can really carry out lie inside the black lines:</p>
<img src="img/polygon.svg" alt="a region with five corners: no doors and no windows, 4 doors, 4 doors and 3 windows, 2 doors and 6 windows, 6 windows; a red path goes from the first corner up to 6 windows and on to 2 doors and 6 windows, a blue one goes the other way round"/>
<p>What do the five corners bring?</p>
<table class="steps">
<thead><tr><th>doors</th><th>windows</th><th>brings</th></tr></thead>
<tbody>
<tr><td>0</td><td>0</td><td>0</td></tr>
<tr><td>4</td><td>0</td><td>12</td></tr>
<tr><td>4</td><td>3</td><td>27</td></tr>
<tr><td>2</td><td>6</td><td class="result">36</td></tr>
<tr><td>0</td><td>6</td><td>30</td></tr>
</tbody>
</table>
<p>The best is $2$ doors and $6$ windows. But why only look at corners? <b>From any other point you can move on without losing anything.</b> Walk straight in a direction that brings more, until something runs out. Then walk along that line, and in the end you stand in a corner.</p>

<h3 id="the-tableau">One Step after the Other</h3>
<p>You don't have to know all corners. With fifty products there are far too many. Begin with nothing and write down what is left in the workshop:</p>
<table class="steps">
<thead><tr><th>plan</th><th>brings</th><th>frames left</th><th>panes left</th><th>hours left</th></tr></thead>
<tbody>
<tr><td>nothing</td><td>0</td><td>4</td><td>12</td><td>18</td></tr>
<tr><td>6 windows</td><td>30</td><td>4</td><td>0</td><td>6</td></tr>
<tr><td>6 windows, 2 doors</td><td class="result">36</td><td>2</td><td>0</td><td>0</td></tr>
</tbody>
</table>
<p>Windows bring more, so make as many as you can. The glass is enough for $6$ and the hours for $9$. The glass runs out first, so it is $6$.</p>
<p>Now six hours are left. That is enough for two doors, and the frames would do for four. So it is $2$, and the hours are gone.</p>
<p>Can you still gain something by a swap? Leave out a window, and you have two more hours. That makes two thirds of a door, which brings $2$. But the window brought $5$. So no. <b>If no single swap brings anything, you are at the top.</b> You don't have to look any further.</p>
<p>Why is that so certain? Could there be a better corner far away? The region has no dents. So a straight line to that corner would lie inside it, and it would go uphill from where you stand. Then you would have noticed it at the first step.</p>

<h3 id="one-more-hour">What Is One More Hour Worth?</h3>
<p>Somebody offers to help for an hour. What should the carpenter pay?</p>
<p>With one more hour she can make a third of a door, and that brings $1$. So up to a hundred euros is fine. A pane of glass is worth $1.5$ to her. She makes half a window more and saves the hour for it at the doors. Another frame is worth nothing, because two are left over anyway.</p>
<p>Calculate $12$ panes at $1.5$ and $18$ hours at $1$. That is $18 + 18 = 36$, exactly what her plan brings. This isn't a coincidence. It is called <a href="../lp-duality/index.html">duality</a>, and for many companies these prices are more important than the plan itself.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>Whenever something is limited and you want the most of it, or the least:</p>
<ul>
<li><b>Mixing.</b> Which feed gives the animals all they need and costs the least?</li>
<li><b>Planning shifts and flights.</b> Every flight needs a crew, and nobody may fly too long.</li>
<li><b>Transport.</b> From three warehouses to twenty shops, as cheaply as possible.</li>
<li><b>Drawing a line through points</b> so that the largest error is as small as possible.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>It may give you half a window.</b> The best corner doesn't have to be a whole number. If you may only have whole ones, rounding isn't always right, and the search gets much harder.</p>
<p><b>Nothing isn't always allowed.</b> If she has promised three doors, she can't begin with nothing. Then you first have to look for any plan that is possible at all. You do that with the same method. You let it make the broken promises as small as possible.</p>
<p><b>No limit at all.</b> If nothing runs out, the answer is infinitely much. In real life that means that you have forgotten something.</p>
<p><b>Going round in circles.</b> Sometimes a step changes the table but not the plan. If you are unlucky, you come back to where you were. It never happens if you always take the first product in the list that brings something, and not the best one.</p>
<p><b>There are nasty examples.</b> For ten products somebody has built one where the walk visits all $1{,}024$ corners. In practice it needs about as many steps as there are things that can run out. For really large tasks there are methods that walk through the middle.</p>
<p>In books the task is a linear program, and what is left over is the slack. George Dantzig found the method in 1947, for the planning of the US Air Force. The nasty example is from Victor Klee and George Minty.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>best_plan(stock, needs, brings) {
  plan <- nothing
  loop {
    p <- a product that still brings something,
         after all the swaps it needs
    if there is none: return plan        # the top
    for each thing in stock that p uses up:
      how much of p until it runs out?
    if nothing runs out: return "no limit"
    r <- the thing that runs out first
    make as much of p as r allows
    write the table anew: p takes the place of r
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Go back to the start and make the steps one by one. The red point is the plan. In the table each line is something the plan uses or something that is left over, and the last line says what more of it would bring. Then change the rule and see how the walk goes round the other side.</p>
'''
demo_js = ESC + r'''

const SX_CODE = ['begin with nothing', 'nothing is not allowed: first look for any plan', 'which product still brings something?', 'make as much as you can, until something runs out', 'nothing brings more: this is the top', 'nothing runs out: there is no limit', 'back at an earlier table: round in circles', 'no plan keeps all the promises'];
let sxPlayer = null, sxLP = null;
const sxNum = v => { const r = Math.round(v * 1000) / 1000; return Math.abs(r) < 1e-9 ? '0' : String(r); };
function sxName(j) { const n = sxLP.c.length, m = sxLP.b.length; return sxLP.names ? sxLP.names[j] : j < n ? 'x' + (j + 1) : j < n + m ? 'left ' + (j - n + 1) : 'short'; }
function sxRegion() {                       // the feasible polygon of a 2-variable LP, clipped to the view
    const { A, b } = sxLP, B = sxLP.box;
    let P = [[0, 0], [B, 0], [B, B], [0, B]];
    A.forEach((row, i) => {
        const val = p => row[0] * p[0] + row[1] * p[1] - b[i], Q = [];
        P.forEach((p, k) => { const q = P[(k + 1) % P.length], vp = val(p), vq = val(q);
            if (vp <= 1e-12) Q.push(p);
            if ((vp < -1e-12 && vq > 1e-12) || (vp > 1e-12 && vq < -1e-12)) { const t = vp / (vp - vq); Q.push([p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])]); } });
        P = Q;
    });
    return P;
}
function sxDraw(f) {
    let html = '';
    if (sxLP.c.length === 2) {
        const B = sxLP.box, S = 280 / B, X = v => 40 + v * S, Y = v => 300 - v * S;
        let svg = '<svg viewBox="0 0 360 330" width="360" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the possible plans and the current one">';
        svg += '<line x1="40" y1="300" x2="' + X(B) + '" y2="300" stroke="#999999"/><line x1="40" y1="300" x2="40" y2="' + Y(B) + '" stroke="#999999"/>';
        svg += '<text x="' + X(B) + '" y="318" text-anchor="end" font-size="11" fill="gray">' + B + '</text><text x="34" y="' + (Y(B) + 10) + '" text-anchor="end" font-size="11" fill="gray">' + B + '</text>';
        const R = sxRegion();
        if (R.length > 2) svg += '<polygon points="' + R.map(p => X(p[0]) + ',' + Y(p[1])).join(' ') + '" fill="#dde6ff" stroke="blue" stroke-width="1.2"/>';
        if (f.path.length > 1) svg += '<polyline points="' + f.path.map(p => X(p[0]) + ',' + Y(p[1])).join(' ') + '" fill="none" stroke="red" stroke-width="1.8"/>';
        const p = f.path[f.path.length - 1];
        svg += '<circle cx="' + X(p[0]) + '" cy="' + Y(p[1]) + '" r="5" fill="red"/>';
        html += svg + '</svg>';
    }
    if (f.T) {
        const n = sxLP.c.length, m = sxLP.b.length, cols = [...Array(n + m).keys()];
        if (f.phase === 1) cols.push(n + m);
        let t = '<table class="sxtab"><tr><th></th>' + cols.map(j => '<th>' + sxName(j) + '</th>').join('') + '<th>how much</th></tr>';
        f.T.forEach((row, i) => t += '<tr><th>' + sxName(f.basis[i]) + '</th>' + cols.map(j => '<td' + (i === f.pr && j === f.pc ? ' style="color: red; font-weight: bold;"' : '') + '>' + sxNum(row[j]) + '</td>').join('') + '<td>' + sxNum(row[row.length - 1]) + '</td></tr>');
        t += '<tr><th>' + (f.phase === 1 ? 'helps' : 'brings') + '</th>' + cols.map(j => '<td>' + sxNum(f.Z[j]) + '</td>').join('') + '<td>' + sxNum(f.Z[f.Z.length - 1]) + '</td></tr></table>';
        html += t;
    }
    return html;
}
function sxLoad(lp) {
    sxLP = lp;
    const { A, b, c } = lp, n = c.length, m = b.length, N = n + m + 1;
    const T0 = A.map((row, i) => { const t = new Array(N + 1).fill(0); row.forEach((v, j) => t[j] = v); t[n + i] = 1; t[n + m] = -1; t[N] = b[i]; return t; });
    const Z0 = new Array(N + 1).fill(0); c.forEach((v, j) => Z0[j] = v);
    const rule = document.getElementById('sxrule').value, path = [new Array(n).fill(0)];
    const frames = [{ line: 0, path: path.slice(), T: T0, Z: Z0, basis: A.map((_, i) => n + i), phase: Math.min(...b) < 0 ? 1 : 2, note: 'begin with nothing' + (Math.min(...b) < 0 ? ', but that breaks a promise' : '') }];
    let k = 0;
    const res = simplex(A, b, c, { rule, maxSteps: 2000, onStep: st => {
        k++; path.push(st.x);
        const pc = st.enter, pr = st.basis.indexOf(st.enter);
        frames.push({ line: st.enter === n + m && st.phase === 1 && k === 1 ? 1 : 3, path: path.slice(), T: st.T, Z: st.Z, basis: st.basis, phase: st.phase, pr, pc,
            note: 'step ' + k + ': more of ' + sxName(st.enter) + ' until ' + sxName(st.leave) + ' is 0. The plan is (' + st.x.map(sxNum).join(', ') + (st.phase === 1 ? '), and the promises are still short by ' + sxNum(-st.value) : ') and brings ' + sxNum(st.value)) }); } });
    const last = frames[frames.length - 1], end = { ...last, pr: -1, pc: -1 };
    if (res.status === 'optimal') Object.assign(end, { line: 4, note: 'the top after ' + res.steps + ' steps: (' + res.x.map(sxNum).join(', ') + ') brings ' + sxNum(res.value) });
    else if (res.status === 'unbounded') Object.assign(end, { line: 5, note: 'nothing runs out, so there is no limit (' + res.steps + ' steps)' });
    else if (res.status === 'cycled') Object.assign(end, { line: 6, note: 'round in circles: after ' + res.steps + ' steps the table is one we have had before, and it would go on for ever' });
    else Object.assign(end, { line: 7, note: 'no plan keeps all the promises (' + res.steps + ' steps)' });
    frames.push(end);
    if (!sxPlayer) sxPlayer = new Player(document.getElementById('sxplayer'), { code: SX_CODE, frames: [], draw: sxDraw });
    sxPlayer.load(frames);
    sxPlayer.go(1e9);
}
function sxTextbook() { sxLoad({ A: [[1, 0], [0, 2], [3, 2]], b: [4, 12, 18], c: [3, 5], box: 8, names: ['doors', 'windows', 'frames left', 'panes left', 'hours left'] }); }
function sxRandom() {
    // a few random constraints, one of them x + y >= k so that phase 1 has work to do
    for (;;) {
        const A = [], b = [], k = 2 + Math.floor(Math.random() * 4);
        A.push([-1, -1]); b.push(-k);
        for (let i = 0; i < 3; i++) { const p = 1 + Math.floor(Math.random() * 4), q = 1 + Math.floor(Math.random() * 4); A.push([p, q]); b.push(p * q * (3 + Math.floor(Math.random() * 5))); }
        const c = [1 + Math.floor(Math.random() * 5), 1 + Math.floor(Math.random() * 5)];
        const bx = Math.min(...A.slice(1).map((r, i) => b[i + 1] / r[0])), by = Math.min(...A.slice(1).map((r, i) => b[i + 1] / r[1]));
        if (simplex(A, b, c).status === 'optimal') return sxLoad({ A, b, c, box: Math.ceil(Math.max(bx, by, k)) + 1 });
    }
}
function sxBeale() { sxLoad({ A: [[0.25, -8, -1, 9], [0.5, -12, -0.5, 3], [0, 0, 1, 0]], b: [0, 0, 1], c: [0.75, -20, 0.5, -6] }); }
function sxKleeMinty() {
    const d = +document.getElementById('sxd').value;
    sxLoad({ A: Array.from({ length: d }, (_, i) => Array.from({ length: d }, (_, j) => j < i ? 2 ** (i - j + 1) : j === i ? 1 : 0)),
             b: Array.from({ length: d }, (_, i) => 5 ** (i + 1)), c: Array.from({ length: d }, (_, j) => 2 ** (d - 1 - j)), ...(d === 2 ? { box: 26 } : {}) });
}
function sxReload() { if (sxLP) sxLoad(sxLP); }
'''
demo_html = r'''
<script src="../player.js"></script>
<style>.sxtab { border-collapse: collapse; margin: 0.5em 0; font-size: 0.85em; } .sxtab td, .sxtab th { padding: 0.15em 0.5em; text-align: right; } .sxtab tr:last-child td, .sxtab tr:last-child th { border-top: 1px solid currentColor; }</style>
<div id="demo">
  <label>take <select id="sxrule" onchange="sxReload()"><option value="bland" selected>the first that brings something</option><option value="largest">the one that brings most</option></select></label>
  <button onClick="sxTextbook()">Doors and windows</button>
  <button onClick="sxRandom()">Another one, with a promise</button>
  <button onClick="sxBeale()">Round in circles</button>
  <button onClick="sxKleeMinty()">A nasty one</button>
  <label>with this many products <select id="sxd"><option>2</option><option selected>3</option><option>4</option><option>6</option></select></label>
  <div id="sxplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1287/moor.2.2.103">New Finite Pivoting Rules for the Simplex Method</a> - Bland (1977), the rule that cannot cycle.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/990308.990310">Smoothed Analysis of Algorithms: Why the Simplex Algorithm Usually Takes Polynomial Time</a> - Spielman and Teng (2004).</li>',
 '<li><a href="../gauss-jordan/index.html">Gauss-Jordan Elimination</a> - the row operations every pivot performs.</li>',
 '<li><a href="../min-cost-flow/index.html">Minimum-Cost Flow</a> - a linear program with a faster special-purpose method.</li>',
]
page('simplex/index.html', 'Simplex Method', body, 'cores/simplex.js', demo_js, demo_html, 'sxTextbook();', further)
