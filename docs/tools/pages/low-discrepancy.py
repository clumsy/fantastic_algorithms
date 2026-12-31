import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to know how deep a lake is on average. You row out and let down a line with a weight, here and there. But where exactly?</p>
<p>If you choose the places at random, some of them lie close together, and somewhere there is a whole bay where you have never been. If you take a regular grid, you have to know beforehand how often you want to measure. Perhaps in the end there is time for more, or for less.</p>
<p>Is there an order in which <b>every new place falls into a large gap</b>? Then you could stop at any time, and the lake would be covered evenly so far.</p>
<p>There is. Computers use it to draw light and shadow in films, to work out prices at the stock exchange, and wherever an average over very many possibilities is needed.</p>
<p>I like it because the trick is so simple. Count, and read the numbers backwards.</p>

<h3 id="mirrored-digits">Along a Straight Path</h3>
<p>Let us begin with a path that is one kilometre long. Where do you measure first? In the middle. After that in the middle of the left half, then of the right half, and then in the four quarters.</p>
<p>You can get these places by counting. Write the number with zeros and ones, as a computer does. Read it backwards, and put "0." in front. The first digit then means halves, the second quarters, the third eighths:</p>
<table class="steps">
<thead><tr><th>number</th><th>zeros and ones</th><th>backwards</th><th>place</th></tr></thead>
<tbody>
<tr><td>1</td><td>1</td><td>0.1</td><td>1/2</td></tr>
<tr><td>2</td><td>10</td><td>0.01</td><td>1/4</td></tr>
<tr><td>3</td><td>11</td><td>0.11</td><td>3/4</td></tr>
<tr><td>4</td><td>100</td><td>0.001</td><td>1/8</td></tr>
<tr><td>5</td><td>101</td><td>0.101</td><td class="result">5/8</td></tr>
<tr><td>6</td><td>110</td><td>0.011</td><td>3/8</td></tr>
<tr><td>7</td><td>111</td><td>0.111</td><td>7/8</td></tr>
</tbody>
</table>
<p>After seven measurements there is one at every eighth. And why does it work? When you count, the last digit changes every time, from 0 to 1 and back. Read backwards it is the first one, and this decides whether you are in the left or in the right half. So you change sides with every step, and never stay in the same corner for long.</p>

<h3 id="a-lake">Now the Whole Lake</h3>
<p>A place on a lake needs two numbers, how far across and how far up. If you took the same one for both, all places would lie on a slanting line. So take a different way of counting for the second one. Count in threes, with the digits 0, 1 and 2, and read that backwards. It gives thirds and ninths:</p>
<table class="steps">
<thead><tr><th>number</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th></tr></thead>
<tbody>
<tr><td>across</td><td>1/2</td><td>1/4</td><td>3/4</td><td>1/8</td><td>5/8</td></tr>
<tr><td>up</td><td>1/3</td><td>2/3</td><td>1/9</td><td>4/9</td><td>7/9</td></tr>
</tbody>
</table>
<p>On the left you see 256 places chosen at random, and on the right 256 places that were found like this. The left ones have heaps and holes. On the right there are none:</p>
<img src="img/points.svg" alt="two squares with 256 points each; on the left the random points form heaps and leave holes; on the right the points are spread evenly"/>
<p>There is an even simpler way. Always go the same step further, and when you reach the edge, begin again on the other side. The step has to be chosen well. A good one is about $0.755$ across and $0.570$ up. You find that in the demo as well.</p>

<h3 id="discrepancy-and-error">How Much Does It Help?</h3>
<p>I took a lake whose depth I know exactly. It is one metre deep in one corner and gets deeper to more than seven in the opposite one. On average it is $2.95$. That is how far off you usually are:</p>
<table class="steps">
<thead><tr><th>measurements</th><th>at random</th><th>spread evenly</th></tr></thead>
<tbody>
<tr><td>100</td><td>0.11</td><td>0.07</td></tr>
<tr><td>1,000</td><td>0.035</td><td>0.009</td></tr>
<tr><td>10,000</td><td>0.012</td><td class="result">0.0013</td></tr>
</tbody>
</table>
<p>At random you have to measure a hundred times as often for one more correct digit. Spread evenly, a little more than ten times is enough.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what the places are for:</p>
<ul>
<li><b>An average over an area or over a few quantities.</b> Take this.</li>
<li><b>You know how often you will measure.</b> Then a grid is fine too, or one place in each of many equal squares.</li>
<li><b>No two places may be too close, as with trees in a wood.</b> See <a href="../poisson-disk/index.html">places with a minimum distance</a>.</li>
<li><b>Very many quantities at once, say more than twenty.</b> Then it gets difficult, and simple counting isn't enough any more. Programs take something called Sobol points for that, or choose at random after all.</li>
<li><b>Nobody may guess the places.</b> Then this is wrong, because anybody can work them out. Take real chance.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Begin with 1, not with 0.</b> The number 0 always gives the corner.</p>
<p><b>Take different ways of counting that don't fit together,</b> in twos, threes, fives and sevens. With twos and fours the points would form patterns.</p>
<p><b>You don't know how far off you are.</b> At random you could tell from how much the results differ. Here everybody gets the same places. As a way out, shift all of them by the same random amount, and do that a few times.</p>
<p><b>Don't take out single ones.</b> If you leave out every second measurement, only half of the lake is left.</p>
<p>Johannes van der Corput described the trick for the path in 1935, and John Halton the one for areas in 1960. In books such numbers are called low-discrepancy sequences.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>backwards(i, b) {         # count in twos, threes, ...
  place <- 0
  step <- 1 / b
  while i > 0 {
    place <- place + (last digit of i) * step
    i <- i without its last digit
    step <- step / b
  }
  return place
}

measure_at(i) {              # i = 1, 2, 3, ...
  return backwards(i, 2) across, backwards(i, 3) up
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose how the places are found and how many there are. Can you see the holes with random ones? The lines below show how far off the average is with more and more measurements. The lower, the better.</p>
'''
demo_js = ESC + r'''

const LD_F = [
    { name: 'the lake that gets deeper towards one corner', f: (x, y) => Math.exp(x + y), I: (Math.E - 1) ** 2 },
    { name: 'the lake with a hollow in the middle', f: (x, y) => Math.exp(-((x - 0.5) ** 2 + (y - 0.5) ** 2) * 8), I: (() => { const e = t => { let s = 0; for (let k = 0; k < 20000; k++) { const x = (k + 0.5) / 20000; s += Math.exp(-((x - 0.5) ** 2) * 8); } return s / 20000; }; const v = e(); return v * v; })() },
    { name: 'the round lake with a depth of 1', f: (x, y) => x * x + y * y < 1 ? 1 : 0, I: Math.PI / 4 },
];
function ldPoints(kind, n) { return Array.from({ length: n }, (_, i) => kind === 'random' ? [Math.random(), Math.random()] : kind === 'r2' ? r2(i) : halton(i + 1, 2)); }
function ldDraw() {
    const kind = document.getElementById('ldk').value, n = +document.getElementById('ldn').value, F = LD_F[+document.getElementById('ldf').value];
    const S = 260, P = ldPoints(kind, n);
    let svg = '<svg viewBox="0 0 ' + (S + 20) + ' ' + (S + 20) + '" width="' + (S + 20) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" aria-label="the places">';
    svg += '<rect x="10" y="10" width="' + S + '" height="' + S + '" fill="none" stroke="#999999"/>';
    const r = n > 1000 ? 1 : n > 300 ? 1.6 : 2.4;
    P.forEach(([x, y]) => svg += '<circle cx="' + (10 + x * S).toFixed(1) + '" cy="' + (10 + (1 - y) * S).toFixed(1) + '" r="' + r + '" fill="black"/>');
    document.getElementById('ldfig').innerHTML = svg + '</svg>';
    // the error chart
    const ns = [], E = { random: [], halton: [], r2: [] };
    for (let m = 16; m <= 16384; m *= 2) { ns.push(m); for (const k in E) E[k].push(Math.max(Math.abs(estimate(F.f, m, k) - F.I), 1e-9)); }
    const W = 480, L = 50, R = 460, T = 10, B = 200, lx = v => L + Math.log2(v / 16) / 10 * (R - L);
    const lo = -8, hi = 0, ly = e => T + (hi - Math.max(lo, Math.log10(e))) / (hi - lo) * (B - T);
    let g = '<svg viewBox="0 0 ' + W + ' 240" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="how far off the average is, for more and more measurements">';
    g += '<line x1="' + L + '" y1="' + B + '" x2="' + R + '" y2="' + B + '" stroke="#999999"/><line x1="' + L + '" y1="' + T + '" x2="' + L + '" y2="' + B + '" stroke="#999999"/>';
    [[0, /*math 10 gray end 1*/''], [-2, /*math 10 gray end 10^{-2}*/''], [-4, /*math 10 gray end 10^{-4}*/''], [-6, /*math 10 gray end 10^{-6}*/''], [-8, /*math 10 gray end 10^{-8}*/'']].forEach(([p, power]) => g += '<g transform="translate(' + (L - 5) + ',' + (ly(10 ** p) + 4) + ')">' + power + '</g>');
    [16, 128, 1024, 16384].forEach(m => g += '<text x="' + lx(m) + '" y="' + (B + 14) + '" text-anchor="middle" font-size="10" fill="gray">' + m + '</text>');
    g += '<g transform="translate(' + ((L + R) / 2) + ',' + (B + 30) + ')">' + /*text 11 gray middle measurements*/'' + '</g>';
    [['random', 'black', 'at random'], ['halton', 'blue', 'read backwards'], ['r2', 'darkorange', 'same step']].forEach(([k, c, name], i) => {
        g += '<path d="M' + ns.map((m, j) => lx(m).toFixed(1) + ',' + ly(E[k][j]).toFixed(1)).join(' L') + '" fill="none" stroke="' + c + '" stroke-width="1.5"/>';
        g += '<text x="' + (R - 4) + '" y="' + (T + 14 + 16 * i) + '" text-anchor="end" font-size="12" fill="' + c + '">' + name + '</text>';
    });
    document.getElementById('lderr').innerHTML = g + '</svg>';
    const est = estimate(F.f, n, kind);
    document.getElementById('ldnote').textContent = 'With ' + n.toLocaleString() + ' measurements the average depth comes out as ' + est.toFixed(4) + '. In truth it is ' + F.I.toFixed(4) + ', so it is off by ' + Math.abs(est - F.I).toFixed(4) + '.' + (n <= 512 ? ' The worst corner piece of the square has ' + (100 * starDiscrepancy(P)).toFixed(1) + ' percent too many or too few of the places.' : '');
}
'''
demo_html = r'''
<div id="demo">
  <label>places <select id="ldk" onchange="ldDraw()"><option value="random">at random</option><option value="halton" selected>read backwards</option><option value="r2">always the same step</option></select></label>
  <label>how many <select id="ldn" onchange="ldDraw()"><option>64</option><option selected>256</option><option>1024</option><option>4096</option></select></label>
  <label>lake <select id="ldf" onchange="ldDraw()"><option value="0" selected>deeper towards one corner</option><option value="1">with a hollow in the middle</option><option value="2">round</option></select></label>
  <button onClick="ldDraw()">Again</button>
  <div id="ldfig"></div>
  <p id="ldnote"></p>
  <div id="lderr"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01386213">On the Efficiency of Certain Quasi-Random Sequences of Points in Evaluating Multi-Dimensional Integrals</a> - Halton (1960).</li>',
 '<li>The Unreasonable Effectiveness of Quasirandom Sequences - Martin Roberts (2018), the blog post that introduced the R2 sequence.</li>',
 '<li>Random Number Generation and Quasi-Monte Carlo Methods - Harald Niederreiter (SIAM, 1992), the standard reference.</li>',
]
page('low-discrepancy/index.html', 'Low-Discrepancy Sequences', body, 'cores/low-discrepancy.js', demo_js, demo_html, 'ldDraw();', further)
