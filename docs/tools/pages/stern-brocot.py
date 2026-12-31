import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A year lasts about $365.2422$ days. So a calendar needs an extra day now and then. One every four years is a little too many. Is there a better rule with small numbers?</p>
<p>There is, and you find it by walking down a tree. This tree holds every fraction there is, and you look for yours as in a dictionary. On the way you meet all the good and simple answers. Clockmakers chose their wheels like this, and musicians divide the octave with it.</p>
<p>The mathematician Moritz Stern and the clockmaker Achille Brocot found the tree independently, around 1860.</p>
<p>I like it because it adds fractions in the way that you were always told not to.</p>

<h3 id="mediants">Leap Years</h3>
<p>You look for a simple fraction close to $0.2422$. It lies between $\frac{0}{1}$ and $\frac{1}{1}$. Add the tops and add the bottoms. That gives $\frac{1}{2}$, which is always somewhere between the two. It is too large, so go on between $\frac{0}{1}$ and $\frac{1}{2}$:</p>
<table class="steps">
<thead><tr><th>between</th><th>try</th><th>is</th><th></th></tr></thead>
<tbody>
<tr><td>0/1 and 1/1</td><td>1/2</td><td>0.5</td><td>too large</td></tr>
<tr><td>0/1 and 1/2</td><td>1/3</td><td>0.3333</td><td>too large</td></tr>
<tr><td>0/1 and 1/3</td><td class="result">1/4</td><td>0.25</td><td>too large</td></tr>
<tr><td>0/1 and 1/4</td><td>1/5</td><td>0.2</td><td>too small</td></tr>
<tr><td>1/5 and 1/4</td><td>2/9</td><td>0.2222</td><td>too small</td></tr>
<tr><td colspan="4">five more, all too small</td></tr>
<tr><td>7/29 and 1/4</td><td class="result">8/33</td><td>0.2424</td><td>too large</td></tr>
</tbody>
</table>
<p><b>$\frac{1}{4}$ is the rule of Julius Caesar.</b> It is wrong by one day in $128$ years.</p>
<p><b>$\frac{8}{33}$ is much better.</b> With $8$ leap years in $33$ the calendar is wrong by one day in $4{,}500$ years. Our own calendar has $97$ in $400$, and there it is one day in $3{,}300$ years. So a rule with smaller numbers would be more exact. Omar Khayyam knew that
in Persia nine hundred years ago.</p>

<h3 id="the-tree">The Tree of All Fractions</h3>
<p>Whichever way you turn, you always come to a new fraction. Draw all the ways, and you get this tree. The red way leads to $\frac{3}{5}$. $\frac{1}{1}$ is too large, so go left, $\frac{1}{2}$ is too small, so go right, and $\frac{2}{3}$ is too large, so go left again:</p>
<img src="img/tree.svg" alt="the first five levels of the Stern-Brocot tree, from 1/1 at the root through 1/2 and 2/1 down to 1/5 ... 5/1, with the path L R L from the root to 3/5 drawn in red" style="display: block; width: 90%; margin: 2em auto;"/>
<p><b>Every fraction is in it, and only once.</b> And all of them are as simple as can be. You will never see $\frac{2}{4}$. The reason is a small calculation that comes out as $1$ for all neighbours. For $\frac{1}{5}$ and $\frac{1}{4}$ it is $5 \cdot 1 - 1 \cdot 4 = 1$. If you put a new one in
between, it is true again on both sides. If a fraction could be shortened, the result would have to be divisible by the same number, and $1$ isn't.</p>
<p><b>The first good one is the simplest.</b> Between two neighbours there is no fraction with a smaller bottom than the one that you try next. So whatever you meet on the way is the best you can get with numbers of that size.</p>

<h3 id="continued-fractions">Taking Large Steps</h3>
<p>On the way to $0.2422$ you go left four times and then right seven times. The places where you turn are the really good ones, $\frac{1}{4}$ and $\frac{7}{29}$ and $\frac{8}{33}$. Can you find out how long each stretch is without trying every step?</p>
<p><b>Yes, by dividing.</b> $1 / 0.2422 = 4.1288$. The $4$ is the first stretch. Then $1 / 0.1288 = 7.76$. The $7$ is the second. Then $1 / 0.76 = 1.3$, and so on. This is written as
$$0.2422 = \cfrac{1}{4 + \cfrac{1}{7 + \cfrac{1}{1 + \cdots}}}$$
and called a continued fraction. It is the same as <a href="../extended-euclid/index.html">Euclid's algorithm</a>.</p>
<p><b>For $\pi$ the numbers are $3, 7, 15, 1, 292$.</b> If you stop after the $7$, you get $\frac{22}{7}$. After the next two you get $\frac{355}{113}$, which is right to six places. And why is it so good? Because a very large number comes next. You would have to go $292$ steps in one direction before
you get anything better.</p>

<h3 id="farey-sequences">All Fractions up to Five</h3>
<p>Write down all fractions from $0$ to $1$ whose bottom is at most $5$, in order:</p>
$$\tfrac{0}{1}, \tfrac{1}{5}, \tfrac{1}{4}, \tfrac{1}{3}, \tfrac{2}{5}, \tfrac{1}{2}, \tfrac{3}{5}, \tfrac{2}{3}, \tfrac{3}{4}, \tfrac{4}{5}, \tfrac{1}{1}$$
<p>This is called a Farey sequence. It is the part of the tree where the bottoms aren't too large yet. Each one is again the sum, top and bottom, of its two neighbours. If you know two in a row, you can compute the next one with a single division, without sorting anything.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>Take it whenever you want small whole numbers for a crooked one:</p>
<ul>
<li><b>Gears.</b> You need a ratio of $0.2422$, but no wheel may have more than $40$ teeth. Take $8$ and $33$.</li>
<li><b>Computers with rounding errors.</b> A program shows $0.3333333$. What was meant? Look for the simplest fraction nearby. Python does this with <code>limit_denominator</code>.</li>
<li><b>Music.</b> A fifth is $0.585$ of an octave. Good fractions for that are $\frac{3}{5}$, $\frac{7}{12}$ and $\frac{24}{41}$. That is why the piano has twelve keys in an octave.</li>
</ul>
<p><b>Mind the size.</b> One step at a time is slow if a stretch is long. To get to $\frac{1}{1{,}000{,}000}$ you go left almost a million times. So divide and take the whole stretch at once.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># one step at a time
search(x) {
  low <- 0/1
  high <- 1/0
  repeat {
    m <- (top + top) / (bottom + bottom) of the two
    if m = x: return
    if m &lt; x: low <- m, else high <- m
  }
}

# whole stretches at once
stretches(p, q) {
  while q != 0 {
    a <- p / q, rounded down
    output a
    (p, q) <- (q, p - a * q)
  }
}

# the places where you turn
turns(a0, a1, ...) {
  (h, h1) <- (1, 0)
  (k, k1) <- (0, 1)
  for each a {
    (h, h1) <- (a * h + h1, h)
    (k, k1) <- (a * k + k1, k)
    output h / k
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Write a number, and say how large the bottom may be. You see the length of each stretch, the places where you turn, and the best fraction for you.
Try the year, and then $33$.</p>
'''
demo_js = ESC + r'''

function sbParse(s) {                           // a decimal or p/q, exactly, as BigInts
    s = s.trim().replace(/\s+/g, '');
    let m = s.match(/^(-?\d+)\/(\d+)$/);
    if (m) { if (BigInt(m[2]) === 0n) throw new Error('the denominator is 0'); return [BigInt(m[1]), BigInt(m[2])]; }
    m = s.match(/^(-?)(\d*)\.?(\d*)$/);
    if (!m || !(m[2] + m[3])) throw new Error('write a decimal like 3.14159 or a fraction like 355/113');
    return [BigInt(m[1] + (m[2] + m[3] || '0')), 10n ** BigInt(m[3].length)];
}
function sbFmt(x) { return x === 0 ? '0' : x.toExponential(2); }
function sbRun() {
    const out = document.getElementById('sbout');
    try {
        const [p, q] = sbParse(document.getElementById('sbx').value), N = BigInt(document.getElementById('sbn').value);
        if (N < 1n) throw new Error('the bound must be at least 1');
        const cf = continuedFraction(p, q), cv = convergents(cf), x = Number(p) / Number(q);
        const shown = cv.slice(0, 14);
        let rows = '<table class="sbtab"><tr><th>k</th><th>a<sub>k</sub></th><th>convergent</th><th>error</th></tr>';
        shown.forEach(([h, k], i) => { const e = Number(h) / Number(k) - x; rows += '<tr><td>' + i + '</td><td>' + cf[i] + '</td><td>' + h + '/' + k + '</td><td>' + sbFmt(e) + '</td></tr>'; });
        rows += '</table>';
        const path = p > 0n ? sternBrocotPath(p, q) : [];
        const pathText = p > 0n ? (path.length ? path.map(([c, r]) => c + (r > 1n ? '<sup>' + r + '</sup>' : '')).join(' ') : 'the root itself') : 'only for positive numbers';
        const [bh, bk] = bestApproximation(p, q, N);
        out.innerHTML = '<p>[' + cf.slice(0, 1).join('') + (cf.length > 1 ? '; ' + cf.slice(1, 30).join(', ') + (cf.length > 30 ? ', ...' : '') : '') + '] (' + cf.length + ' terms)</p>' + rows + (cv.length > 14 ? '<p>... ' + (cv.length - 14) + ' more convergents, the last one the number itself</p>' : '') +
            '<p>Stern-Brocot path: ' + pathText + '</p><p>best approximation with denominator at most ' + N + ': <b>' + bh + '/' + bk + '</b>, error ' + sbFmt(Number(bh) / Number(bk) - x) + '</p>';
    } catch (e) { out.innerHTML = '<p style="color: red;">' + escapeHtml(String(e.message || e)) + '</p>'; }
}
function sbSet(x) { document.getElementById('sbx').value = x; sbRun(); }
'''
demo_html = r'''
<style>.sbtab { border-collapse: collapse; font-size: 0.8em; margin: 0.5em 0; } .sbtab td, .sbtab th { padding: 0.1em 0.6em; text-align: right; }</style>
<div id="demo">
  <p><label>number <input id="sbx" value="0.2422" size="40" onchange="sbRun()" /></label>
  <label>bottom at most <input id="sbn" value="40" size="8" onchange="sbRun()" /></label>
  <button onClick="sbRun()">Look for it</button></p>
  <p><button onClick="sbSet('3.14159265358979323846264338327950288')">&pi;</button>
  <button onClick="sbSet('2.71828182845904523536028747135266250')">e</button>
  <button onClick="sbSet('1.41421356237309504880168872420969808')">&radic;2</button>
  <button onClick="sbSet('1.61803398874989484820458683436563812')">golden ratio</button>
  <button onClick="sbSet('365.24219')">days in a year</button></p>
  <div id="sbout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1515/crll.1858.55.193">Ueber eine zahlentheoretische Funktion</a> - Stern (1858).</li>',
 '<li>Concrete Mathematics, section 4.5 - Graham, Knuth and Patashnik, the Stern-Brocot tree and the number system it gives.</li>',
]
page('stern-brocot/index.html', 'Stern-Brocot Trees and Continued Fractions', body, 'cores/stern-brocot.js', demo_js, demo_html, 'sbRun();', further)
