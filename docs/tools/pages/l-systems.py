import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>How does a plant know what it should look like? Its seed has no room for a drawing of every leaf. It holds only a few rules, and every part of the plant follows them at the same time.</p>
<p>The biologist Aristid Lindenmayer tried this with letters in 1968. He wanted to describe how a row of algae cells grows. Two tiny rules were enough. Later Przemysław Prusinkiewicz let a pen walk along such letters, and out came ferns, trees and flowers.</p>
<p>Most of the woods in films and games are grown like this today. Nobody draws each tree. Cities, rivers and blood vessels are made in the same way.</p>
<p>I like it because you write one short line, and it turns into a fern.</p>

<h3 id="algae">Two Rules for Algae</h3>
<p>Some cells are large, $A$, and some are small, $B$. There are two rules:</p>
<ul>
<li>A large cell divides: $A$ becomes $AB$.</li>
<li>A small cell grows: $B$ becomes $A$.</li>
</ul>
<p>Begin with one large cell. In each round <em>all</em> letters are replaced at the same time:</p>
<table class="steps">
<thead><tr><th>round</th><th>cells</th><th>how many</th></tr></thead>
<tbody>
<tr><td>0</td><td>A</td><td>1</td></tr>
<tr><td>1</td><td>AB</td><td>2</td></tr>
<tr><td>2</td><td>ABA</td><td>3</td></tr>
<tr><td>3</td><td>ABAAB</td><td>5</td></tr>
<tr><td>4</td><td>ABAABABA</td><td class="result">8</td></tr>
</tbody>
</table>
<p>The numbers are $1, 2, 3, 5, 8$, and each is the sum of the two before it. Those are the Fibonacci numbers, which you also find in sunflowers and pine cones. Nobody put them into the rules.</p>
<p><b>Why all at the same time?</b> Because every cell of a plant grows at once. If you replaced one letter after the other, some parts would be older than others.</p>

<h3 id="the-turtle">A Turtle With a Pen</h3>
<p>Letters aren't a picture yet. So let a turtle walk along them with a pen. It knows only a few commands:</p>
<table class="steps words">
<thead><tr><th>letter</th><th>the turtle</th></tr></thead>
<tbody>
<tr><td>F</td><td>goes one step forward and draws</td></tr>
<tr><td>+ &nbsp; &minus;</td><td>turns left, turns right</td></tr>
<tr><td>[</td><td>remembers where it is</td></tr>
<tr><td>]</td><td>jumps back to that place</td></tr>
<tr><td>anything else</td><td>does nothing</td></tr>
</tbody>
</table>
<p>Read <code>F[+F]F</code>. One step up. Remember this place. Turn left, one step, and that is a twig. Jump back. One more step up, as if the twig had never been there.</p>
<p><b>Now make a rule of it.</b> Every F becomes <code>F[+F]F</code>. After one round there are $3$ sticks, after two $9$, after three $27$. Each twig gets twigs of its own.</p>

<h3 id="rewriting">A Fern</h3>
<p>For a real plant you need one more letter. $X$ is a bud. The turtle ignores it, but in every round it grows into a whole branch with new buds:</p>
<p style="text-align: center;"><code>X = F+[[X]-X]-F[-FX]+X</code> &nbsp; and &nbsp; <code>F = FF</code></p>
<p>The second rule makes everything older twice as long. The turtle turns by $25°$. This is all there is:</p>
<img src="img/plant.svg" alt="the same plant after 1, 2, 3 and 4 rounds, with 3, 18, 84 and 360 sticks; in every round each tip grows into a small copy of the whole plant"/>
<p>In every round each bud becomes a small copy of the whole plant. So the leaves look like the branches, and the branches look like the plant.</p>
<p><b>Nature isn't so tidy.</b> Give a letter several rules and choose one by chance each time. Then no two plants are alike, but they are clearly the same kind. This is how you get a whole wood from one line.</p>

<h3 id="curves">Snowflakes and Dragons</h3>
<p>Without brackets the turtle draws one long line. Take a triangle, <code>F--F--F</code>, and let every side grow a bump: F becomes <code>F+F--F+F</code>, with turns of $60°$. From $3$ sides you get $12$, then $48$, then $192$, and soon you see a snowflake.</p>
<p>Other rules give the dragon curve, which you also get if you fold a strip of paper again and again. The <a href="../hilbert-curve/index.html">Hilbert curve</a> comes to every square of a chessboard exactly once, and it needs only two rules.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>It grows very fast.</b> The snowflake gets four times as many sides in each round. After $30$ rounds that is more than $10^{18}$, and no computer can draw it. Stop as soon as the sticks are smaller than a pixel.</p>
<p><b>You don't need the long string.</b> Go down into the rules only as far as you have to, and draw at once. Then you need memory only for the path to where you are.</p>
<p><b>A closing bracket without an opening one</b> is the usual mistake. The turtle then has no place to jump back to.</p>
<p><b>It is hard to go backwards.</b> From the rules to the plant is easy. But if you want a certain plant, somebody has to try rules until it looks right. For ready pictures, the <a href="../chaos-game/index.html">chaos game</a> has a recipe for that.</p>
<p>In books this is called an L-system, and what you begin with is the axiom.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>grow(start, rules, rounds) {
  s <- start
  repeat rounds times:
    s <- for each letter of s its rule,
         or the letter itself if it has none
  return s
}

walk(s, angle) {
  pen at (0, 0), looking up
  for each letter of s {
    F: draw one step forward
    +: turn left by angle
    -: turn right by angle
    [: put place and direction onto a pile
    ]: take them back from the pile
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose a plant or a curve, or write your own rules, one per line. Try <code>F = F[+F]F</code> and begin with F. If you write several ways with a | between them, one is chosen by chance each time.</p>
'''
demo_js = ESC + r'''

function lsPick() {
    const L = LSYSTEMS[document.getElementById('lsk').value];
    document.getElementById('lsa').value = L.axiom;
    document.getElementById('lsr').value = Object.entries(L.rules).map(([k, v]) => k + ' = ' + (typeof v === 'string' ? v : v.map(x => x[1]).join(' | '))).join('\n');
    document.getElementById('lsang').value = L.angle; document.getElementById('lsn').value = L.n;
    lsRun();
}
function lsRun() {
    const out = document.getElementById('lsnote'), axiom = document.getElementById('lsa').value.trim(), angle = +document.getElementById('lsang').value, n = Math.floor(+document.getElementById('lsn').value);
    const rules = {};
    for (const line of document.getElementById('lsr').value.split('\n')) {
        if (!line.trim()) continue;
        const m = line.match(/^\s*(\S)\s*=\s*(.*)$/);
        if (!m) { out.textContent = 'A rule should look like this: F = F+F--F+F'; return; }
        const alts = m[2].split('|').map(x => x.trim());
        rules[m[1]] = alts.length > 1 ? alts.map(a => [1, a]) : alts[0];
    }
    if (!(n >= 0 && n <= 14) || !isFinite(angle)) { out.textContent = 'Take 0 to 14 rounds, and a number for the angle.'; return; }
    let s = axiom;
    for (let g = 0; g < n; g++) { s = rewrite(s, rules, 1); if (s.length > 2e6) { out.textContent = 'After ' + (g + 1) + ' rounds there are more than 2 million letters. Take fewer rounds.'; return; } }
    const { segs } = turtle(s, angle);
    const W = 380, cv = document.getElementById('lscv'), ctx = cv.getContext('2d');
    ctx.clearRect(0, 0, W, W);
    if (!segs.length) { out.textContent = 'There is nothing to draw, because no F is left.'; return; }
    let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
    for (const [a, b, c, d] of segs) { x0 = Math.min(x0, a, c); x1 = Math.max(x1, a, c); y0 = Math.min(y0, b, d); y1 = Math.max(y1, b, d); }
    const sc = (W - 20) / Math.max(1e-9, x1 - x0, y1 - y0), ox = (W - (x1 - x0) * sc) / 2, oy = (W - (y1 - y0) * sc) / 2;
    const cols = ['#8b4513', '#2a8a2a', '#3aa03a', '#6abf40', '#9bd14a', '#b5d86a'], branched = s.includes('[');
    ctx.lineWidth = segs.length > 20000 ? 0.5 : 1;
    for (const [a, b, c, d, dep] of segs) {
        ctx.strokeStyle = branched ? cols[Math.min(dep, 5)] : '#2563eb';
        ctx.beginPath(); ctx.moveTo(ox + (a - x0) * sc, W - oy - (b - y0) * sc); ctx.lineTo(ox + (c - x0) * sc, W - oy - (d - y0) * sc); ctx.stroke();
    }
    out.textContent = n + ' generation' + (n === 1 ? '' : 's') + ': ' + s.length.toLocaleString('en-US') + ' symbols, ' + segs.length.toLocaleString('en-US') + ' segments.';
}
'''
demo_html = r'''
<div id="demo">
  <label>grow <select id="lsk" onchange="lsPick()"><option value="plant" selected>fern</option><option value="bush">bush, a new one each time</option><option value="koch">snowflake</option><option value="dragon">dragon curve</option><option value="hilbert">Hilbert curve</option><option value="arrowhead">triangle with holes</option></select></label><br/>
  <label>begin with <input id="lsa" size="12"/></label>
  <label>angle <input id="lsang" size="5"/></label>
  <label>rounds <input id="lsn" size="3"/></label><br/>
  <textarea id="lsr" rows="3" cols="50"></textarea><br/>
  <button onClick="lsRun()">Draw</button>
  <div><canvas id="lscv" width="380" height="380" style="width: 380px; max-width: 100%; border: 1px solid gray;"></canvas></div>
  <p id="lsnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0022-5193(68)90079-9">Mathematical Models for Cellular Interactions in Development I</a> - Lindenmayer (1968).</li>',
 '<li>The Algorithmic Beauty of Plants - Prusinkiewicz and Lindenmayer (1990), with the turtle interpretation and stochastic L-systems.</li>',
]
page('l-systems/index.html', 'L-Systems', body, 'cores/l-systems.js', demo_js, demo_html, 'lsPick();', further)
