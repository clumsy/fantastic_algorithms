import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Five guests look for five chairs in the dark. If everybody searches alone, two of them may end up at the same chair, and one chair stays empty. If they push each other away as soon as they get too close, everybody finds one.</p>
<p>The zeros of a formula such as $x^2 - 3x + 2$ can be found in this way. You ask where it becomes $0$. A formula with $x^5$ has five such places, and you want all of them at once.</p>
<p>That comes up more often than you would think. Will this bridge swing itself to pieces? Does this filter whistle? Where do two curves meet? In each case somebody writes down a formula and needs all its zeros.</p>
<p>Karl Weierstrass used the idea in 1891 for a proof. Émile Durand and Immo Kerner found it again in the 1960s, when there were computers to try it on.</p>
<p>I like it because the guesses behave like people. They are polite and give way, and so everybody gets a seat.</p>

<h3 id="two-guests">Two Guests, Two Chairs</h3>
<p>Take $x^2 - 3x + 2$. It is $0$ at $1$ and at $2$, but suppose that we don't know that. We guess $0$ and $4$.</p>
<p>Now each guess takes one step. Put it into the formula, and divide by its distance to the other guess. That is how far it moves back:</p>
<table class="steps">
<thead><tr><th>guess</th><th>formula</th><th>distance to the other</th><th>new guess</th></tr></thead>
<tbody>
<tr><td>0</td><td>2</td><td>0 &minus; 4 = &minus;4</td><td class="result">0 &minus; 2/(&minus;4) = 0.5</td></tr>
<tr><td>4</td><td>6</td><td>4 &minus; 0 = 4</td><td class="result">4 &minus; 6/4 = 2.5</td></tr>
</tbody>
</table>
<p>Do that again, and again:</p>
<table class="steps">
<thead><tr><th>round</th><th>first</th><th>second</th></tr></thead>
<tbody>
<tr><td>0</td><td>0</td><td>4</td></tr>
<tr><td>1</td><td>0.5</td><td>2.5</td></tr>
<tr><td>2</td><td>0.875</td><td>2.125</td></tr>
<tr><td>3</td><td>0.9875</td><td>2.0125</td></tr>
<tr><td>4</td><td class="result">0.99985</td><td class="result">2.00015</td></tr>
</tbody>
</table>
<p>After four rounds you have three correct digits, and from then on their number doubles with every round.</p>

<h3 id="all-roots-at-once">Why You Divide by the Distance</h3>
<p>Our formula can also be written as $(x - 1)(x - 2)$. So at the guess $0$ it is the distance to the first chair times the distance to the second.</p>
<p>You want only the distance to your own chair. So divide by the distance to the other chair. You don't know where that is, but the other guest is on the way there. Take him instead.</p>
<p><b>If the other guest is already sitting, the step is exact.</b> Try it with $0$ and $2$. The formula gives $2$, the distance is $-2$, and you go straight to $1$.</p>
<p><b>If two come close to each other</b>, you divide by a very small number. So both make a large jump and land far apart. Nobody planned that, it follows from the division.</p>
<p>With more guests you divide by the distances to all the others, one after the other:
$$z_i \leftarrow z_i - \frac{p(z_i)}{\prod_{j \ne i} (z_i - z_j)}.$$</p>

<h3 id="chairs-beside-the-line">Chairs Beside the Line</h3>
<p>$x^2 + 1$ is never $0$ for an ordinary number. But with <em>complex</em> numbers it is, at $i$ and at $-i$. You can think of them as points in a plane, one step above and one step below the line of ordinary numbers.</p>
<p><b>So don't begin on the line.</b> If all guesses are ordinary numbers, every calculation gives an ordinary number again. They would run up and down the line for ever and never find a chair beside it.</p>
<p>Begin on a large circle round everything, turned a little so that no two guesses mirror each other. Here seven guests look for seven chairs:</p>
<img src="img/paths.svg" alt="seven coloured paths that begin on a dashed circle and each end at one of seven crosses; some pass close to another cross before they settle"/>
<p>How large must the circle be? Look at how large the numbers in front of the powers are. There is a simple rule for that, and it is in the pseudocode.</p>

<h3 id="aberth">A Faster Version</h3>
<p>Oliver Aberth improved the step in 1973. Each guest first asks <a href="../newtons-method/index.html">Newton's method</a> where he would go if he were alone. Then he corrects that for the others. For $400$ formulas with up to $20$ zeros, the simple version took $30$ rounds on average, and this one took $15$.</p>
<p>It is what serious programs use. The code is hardly longer, so take it if you can.</p>

<h3 id="when-to-stop">When to Stop</h3>
<p><b>Don't wait until the formula gives $0$.</b> A computer rounds after every step, so often it never gets there. Work out how large the rounding errors can be at this place. If the formula gives less than that, you can't get any closer, and the guest may sit down.</p>
<p><b>Two chairs in the same place.</b> $(x - 1)^2$ has the zero $1$ twice. There the curve only touches the line and is very flat. So half of the digits get lost. You get $1.00000004$, and that is no bug. It is all that the numbers can tell you.</p>
<p><b>Formulas that can't stand a touch.</b> James Wilkinson multiplied $(x - 1)(x - 2) \cdots (x - 20)$. That looks harmless. But change one of the numbers by a ten-millionth, and ten of the twenty zeros leave the line, up to $2.8$ away from it. The method finds the right zeros. It is the formula that was changed. Then you need more digits.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how many zeros you need:</p>
<ul>
<li><b>Only $x^2$.</b> Take the formula from school.</li>
<li><b>One zero, and you know about where it is.</b> Take <a href="../newtons-method/index.html">Newton's method</a>.</li>
<li><b>All zeros, up to about $100$.</b> Take what your library has, such as <code>numpy.roots</code>. It turns the formula into a table of numbers and works on that.</li>
<li><b>All zeros of a very large formula, or with hundreds of digits.</b> Then this method is the best, in Aberth's version. The program MPSolve does it like that.</li>
</ul>
<p><b>Don't take them out one by one.</b> You could find one zero, divide it out, and look for the next. But each division makes small errors, and the last zeros suffer from all of them. Here nobody divides the formula.</p>
<p>In books a formula like this is called a polynomial, and its zeros are its roots.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># p(z) = z^n + a[1] * z^(n-1) + ... + a[n]
all_zeros(a) {
  r <- 2 * the largest |a[i]|^(1/i)
  put n guesses evenly on a circle of radius r,
    turned by 0.4 so that none mirrors another
  repeat until everybody sits {
    for each guess z[i] that doesn't sit yet {
      step <- p(z[i])
      for each other guess z[j]:
        step <- step / (z[i] - z[j])
      z[i] <- z[i] - step
      if p(z[i]) is only rounding error:
        z[i] sits after one more step
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Write the numbers in front of the powers, the highest first. For $x^2 - 3x + 2$ that is 1, -3, 2. Then follow the guesses with the arrows. The second method in the list is Aberth's, and it needs fewer rounds.</p>
'''
demo_js = ESC + r'''

let dkHist = null, dkStep = 0, dkC = null;
function dkParse() {
    const parts = document.getElementById('dkc').value.split(',').map(s => s.trim()).filter(s => s.length);
    const c = parts.map(s => {
        const t = s.replace(/\s+/g, '');
        if (/^[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?$/i.test(t)) return [Number(t), 0];
        const m = t.match(/^([-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?)?([-+](?:\d+\.?\d*|\.\d+)?(?:e[-+]?\d+)?)i$/i) || t.match(/^()([-+]?(?:\d+\.?\d*|\.\d+)?)i$/i);
        if (!m) return null;
        const im = m[2] === '' || m[2] === '+' ? 1 : m[2] === '-' ? -1 : Number(m[2]);
        return [m[1] ? Number(m[1]) : 0, im];
    });
    if (c.length < 2 || c.length > 41 || c.some(a => !a || !isFinite(a[0]) || !isFinite(a[1])) || (c[0][0] === 0 && c[0][1] === 0)) return null;
    return c;
}
function dkRun() {
    const out = document.getElementById('dkout'), c = dkParse();
    if (!c) { out.textContent = 'Write 2 to 41 numbers with commas between them, the highest power first, such as 1, -3, 2 or 1, 2i, -3. The first must not be 0.'; return; }
    dkC = c;
    const method = document.getElementById('dkm').value;
    if (method === 'dk') { const r = durandKerner(c, { trace: true }); dkHist = r.history; }
    else {                                    // record Aberth one sweep at a time
        dkHist = [startPoints(monic(c))]; let z = dkHist[0].map(a => a.slice());
        for (let k = 0; k < 500; k++) { const r = aberth(c, { start: z, maxIter: 1 }); z = r.roots.map(a => a.slice()); dkHist.push(z); if (r.converged || dkHist[dkHist.length - 1].every((q, i) => cabs(csub(q, dkHist[dkHist.length - 2][i])) <= 1e-15 * Math.max(1, cabs(q)))) break; }
    }
    dkStep = dkHist.length - 1; dkDraw();
}
function dkGo(d) { if (!dkHist) return; dkStep = Math.max(0, Math.min(dkHist.length - 1, dkStep + d)); dkDraw(); }
function dkDraw() {
    const all = dkHist.flat(), R = Math.max(1e-9, ...all.map(cabs)) * 1.08, W = 360, S = W / 2 / R, X = q => W / 2 + q[0] * S, Y = q => W / 2 - q[1] * S;
    const cols = ['#d63031', '#2962ff', '#27ae60', '#e67e22', '#8e44ad', '#8b4513', '#7f8c8d', '#c0392b', '#16a085', '#2c3e50'];
    let svg = '<svg viewBox="0 0 ' + W + ' ' + W + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg"><line x1="0" y1="' + W / 2 + '" x2="' + W + '" y2="' + W / 2 + '" stroke="gray" stroke-opacity="0.4"/><line x1="' + W / 2 + '" y1="0" x2="' + W / 2 + '" y2="' + W + '" stroke="gray" stroke-opacity="0.4"/>';
    const n = dkHist[0].length;
    for (let i = 0; i < n; i++) {
        const col = cols[i % cols.length], pts = dkHist.slice(0, dkStep + 1).map(z => X(z[i]).toFixed(1) + ',' + Y(z[i]).toFixed(1)).join(' ');
        svg += '<polyline points="' + pts + '" fill="none" stroke="' + col + '" stroke-width="1.2"/><circle cx="' + X(dkHist[0][i]) + '" cy="' + Y(dkHist[0][i]) + '" r="3" fill="none" stroke="' + col + '"/><circle cx="' + X(dkHist[dkStep][i]) + '" cy="' + Y(dkHist[dkStep][i]) + '" r="3.5" fill="' + col + '"/>';
    }
    svg += '</svg>';
    const z = dkHist[dkStep], fmt = q => q[0].toPrecision(10) + (Math.abs(q[1]) < 1e-12 * Math.max(1, Math.abs(q[0])) ? '' : (q[1] < 0 ? ' − ' : ' + ') + Math.abs(q[1]).toPrecision(10) + 'i');
    const res = z.map(q => cabs(horner(monic(dkC), q)));
    document.getElementById('dkout').innerHTML = svg + '<p>Round ' + dkStep + ' of ' + (dkHist.length - 1) + '. The guesses, and how far the formula is from 0 there:</p><pre style="font-size: 0.8em;">' + escapeHtml(z.map((q, i) => fmt(q) + '    |p| = ' + res[i].toExponential(1)).join('\n')) + '</pre>';
}
'''
demo_html = r'''
<div id="demo">
  numbers <input id="dkc" value="1, 0, 0, 0, 0, -1" size="40"/>
  <select id="dkm" onchange="dkRun()"><option value="dk">simple</option><option value="ab">Aberth</option></select>
  <button onClick="dkRun()">Find the zeros</button>
  <button onClick="dkGo(-1e9)">Start</button>
  <button onClick="dkGo(-1)">&larr;</button>
  <button onClick="dkGo(1)">&rarr;</button>
  <button onClick="document.getElementById('dkc').value='1, -10, 35, -50, 24, 0, 0, 1';dkRun()">Seven guests</button>
  <div id="dkout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF02162564">Ein Gesamtschrittverfahren zur Berechnung der Nullstellen von Polynomen</a> - Kerner (1966), Numerische Mathematik.</li>',
 '<li><a rel="external" href="https://doi.org/10.1090/S0025-5718-1973-0329236-7">Iteration Methods for Finding All Zeros of a Polynomial Simultaneously</a> - Aberth (1973), Mathematics of Computation.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF02207694">Numerical Computation of Polynomial Zeros by Means of Aberth\'s Method</a> - Bini (1996), Numerical Algorithms, the method behind MPSolve.</li>',
]
page('durand-kerner/index.html', 'Durand-Kerner: All Roots of a Polynomial', body, 'cores/durand-kerner.js', demo_js, demo_html, 'dkRun();', further)
