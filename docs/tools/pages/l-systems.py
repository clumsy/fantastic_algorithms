import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Take the rules "A becomes AB" and "B becomes A", and start with A. You
get A, AB, ABA, ABAAB, ABAABABA. The lengths are $1, 2, 3, 5, 8$, the
Fibonacci numbers. Two tiny rules, applied to every letter at once, and
something grows. Lindenmayer used them to describe a row of algae cells.</p>
<p>This post describes Lindenmayer systems (L-systems): a string, a set
of rewriting rules applied to every symbol at once, and a turtle that
draws the result. The biologist Aristid Lindenmayer introduced them in
1968 to model how algae and plants grow, cell by cell, and Przemysław
Prusinkiewicz made them the standard tool for drawing plants, set out in
their 1990 book <em>The Algorithmic Beauty of Plants</em>. They generate
classic fractal curves (Koch, dragon, Hilbert, Sierpiński) from rules of
a few characters, trees and shrubs in games and films, and branching
structures such as blood vessels and roads in procedural modelling.</p>
<p>I like them because a grammar, the kind used to describe programming
languages, turns out to describe ferns.</p>

<h3 id="rewriting">Rewriting</h3>
<p>Start from an <em>axiom</em>, say <code>X</code>. In each generation,
replace every symbol that has a rule by its right-hand side, all at the
same time; symbols without rules stay as they are. With the rules
$X \to F{+}[[X]{-}X]{-}F[{-}FX]{+}X$ and $F \to FF$, one generation turns
<code>X</code> into <code>F+[[X]-X]-F[-FX]+X</code>, and every
<code>X</code> in that becomes a whole branch in the next.</p>
<p>Unlike the
grammars used for parsing, which rewrite one symbol at a time, L-systems
rewrite all of them in parallel, the way every cell of a plant grows at
once.</p>
<p>A rule may also have several right-hand sides with weights, chosen
at random each time it is applied, so every plant grown from the same
rules is different.</p>

<h3 id="the-turtle">The Turtle</h3>
<p>The string is read as commands to a pen with a position and a
heading: <code>F</code> draws one step forward, <code>f</code> moves without
drawing, <code>+</code> and <code>-</code> turn by a fixed angle,
<code>[</code> saves the pen's state on a stack and <code>]</code> restores
it, so a bracketed part is a side branch that returns to where it left;
other symbols only steer the rewriting. Here is the plant after one to
four generations, branches coloured by bracket depth:</p>
<img src="img/plant.svg" alt="the fractal plant after 1, 2, 3 and 4 generations, with 3, 18, 84 and 360 segments; each generation replaces every growing tip with a smaller copy of the whole branching pattern" style="display: block; width: 95%; margin: 2em auto;"/>
<p>The string grows geometrically, so the work is linear in the final
length. For the Koch snowflake, axiom <code>F--F--F</code> and rule
$F \to F{+}F{-}{-}F{+}F$ at $60°$, each generation multiplies the number of
segments by $4$ and shrinks nothing, so the drawing is scaled to fit.
From $3$ sides you get $12$, $48$ and $192$.</p>
<p>The demo's code checked that the snowflake has $3 \cdot 4^n$ segments
and closes up, that the L-system for <a href="../hilbert-curve/index.html">Hilbert Curve</a> visits every point
of a $2^n \times 2^n$ grid once, that the dragon curve never draws an edge
twice and ends at distance $2^{n/2}$ from its start, and that brackets
restore the turtle exactly.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>lsystem(axiom, rules, n, angle) {
  s <- axiom
  repeat n times:
    s <- concatenation of rule(c) or c, for c in s
  pen <- (0, 0), heading up; stack <- []
  for c in s {
    F: draw a step forward      f: move
    +: turn left by angle       -: turn right
    [: push pen                 ]: pop pen
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can pick an L-system or write your own: the axiom, one rule
per line as <code>symbol = replacement</code> (several alternatives
separated by <code>|</code> are chosen at random), the angle and the
number of generations.</p>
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
        if (!m) { out.textContent = 'Each rule should look like "F = F+F--F+F".'; return; }
        const alts = m[2].split('|').map(x => x.trim());
        rules[m[1]] = alts.length > 1 ? alts.map(a => [1, a]) : alts[0];
    }
    if (!(n >= 0 && n <= 14) || !isFinite(angle)) { out.textContent = 'Generations between 0 and 14, and a numeric angle.'; return; }
    let s = axiom;
    for (let g = 0; g < n; g++) { s = rewrite(s, rules, 1); if (s.length > 2e6) { out.textContent = 'The string passed 2 million symbols after ' + (g + 1) + ' generations; use fewer.'; return; } }
    const { segs } = turtle(s, angle);
    const W = 380, cv = document.getElementById('lscv'), ctx = cv.getContext('2d');
    ctx.clearRect(0, 0, W, W);
    if (!segs.length) { out.textContent = 'Nothing to draw: the string has no F.'; return; }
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
  <label>system <select id="lsk" onchange="lsPick()"><option value="plant" selected>fractal plant</option><option value="bush">random bush</option><option value="koch">Koch snowflake</option><option value="dragon">dragon curve</option><option value="hilbert">Hilbert curve</option><option value="arrowhead">Sierpiński arrowhead</option></select></label><br/>
  <label>axiom <input id="lsa" size="12"/></label>
  <label>angle <input id="lsang" size="5"/></label>
  <label>generations <input id="lsn" size="3"/></label><br/>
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
