import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>How much did the shop sell from day $40$ to day $90$? And from day $12$
to day $300$? You could add up the days each time. Or you keep one extra
column in your book, the total since the first day. Then every such question
is one subtraction.</p>
<p>These totals are called prefix sums. You know them from the kilometre signs along a road, from a bank balance and from the meter for
electricity. In a program they are often what turns a slow loop inside another loop into a single one.</p>
<p>I like how much one subtraction buys.</p>

<h3 id="range-sums">One Extra Column</h3>
<p>Here is a week in a small shop:</p>
<table class="steps">
<thead><tr><th>day</th><th>sold</th><th>total</th></tr></thead>
<tbody>
<tr><td></td><td></td><td>0</td></tr>
<tr><td>Monday</td><td>3</td><td class="result">3</td></tr>
<tr><td>Tuesday</td><td>5</td><td>8</td></tr>
<tr><td>Wednesday</td><td>2</td><td>10</td></tr>
<tr><td>Thursday</td><td>6</td><td>16</td></tr>
<tr><td>Friday</td><td>4</td><td class="result">20</td></tr>
<tr><td>Saturday</td><td>7</td><td>27</td></tr>
</tbody>
</table>
<p>How much was it from Tuesday to Friday? Up to Friday it was $20$, and up to Monday $3$. So it was $20 - 3 = 17$. Check it:
$5 + 2 + 6 + 4 = 17$.</p>
<p><b>Take the total of the day before you start.</b> This is the place where most mistakes happen. You want Tuesday to be in it, so you take
away what was there on Monday.</p>
<p><b>What is the $0$ at the top for?</b> For questions that begin on Monday. There is no day before it, and the $0$ stands in its place. So the
program needs no special case.</p>
<p><b>What do you save?</b> With the sales of ten years, about $3{,}650$ days, a question takes up to $3{,}650$ additions. For a report with a
thousand questions that can be millions. With the extra column it takes $3{,}650$ additions once, and then a thousand subtractions.</p>
<p>In a program the items are $a[0], a[1]$ and so on. $P[i]$ is the total of the first $i$ of them. The items from $l$ up to, but without, $r$
have the sum $P[r] - P[l]$. If you write it like this, there is no $+ 1$ and no $- 1$ to get wrong.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>Now the same numbers are the kilometres between seven towns. The green signs say how far it is from $A$. For the way from $B$ to $F$ you
don't add up anything. You read the sign in $F$ and take away the one in $B$:</p>
<img src="img/markers.svg" alt="a road through towns A to G with gaps 3, 5, 2, 6, 4, 7; green signs show the distance from A, 0, 3, 8, 10, 16, 20, 27; the trip from B to F is highlighted and is 20 minus 3 = 17" style="display: block; width: 90%; margin: 2em auto;"/>

<h3 id="difference-arrays">The Other Way Round</h3>
<p>Five guests stay in a small hotel from night $1$ to night $3$, and two more from night $3$ to night $6$. How many are there each night?</p>
<p>You could go through all the nights for every booking and add its guests. But it is enough to write down who comes and who goes. On night $1$
five come, and on night $4$ they are gone. On night $3$ two come, and on night $7$ they are gone. Then keep a running total:</p>
<table class="steps">
<thead><tr><th>night</th><th>change</th><th>guests</th></tr></thead>
<tbody>
<tr><td>0</td><td></td><td>0</td></tr>
<tr><td>1</td><td>+5</td><td>5</td></tr>
<tr><td>2</td><td></td><td>5</td></tr>
<tr><td>3</td><td>+2</td><td class="result">7</td></tr>
<tr><td>4</td><td>−5</td><td>2</td></tr>
<tr><td>5</td><td></td><td>2</td></tr>
<tr><td>6</td><td></td><td>2</td></tr>
<tr><td>7</td><td>−2</td><td>0</td></tr>
</tbody>
</table>
<p>On night $3$ the hotel needs seven beds.</p>
<p><b>Every booking costs two notes,</b> even if somebody stays for a year. In the end you go through the nights once. This is called a difference
array. It helps whenever you add something to many stretches and look at the result only at the end: bookings, shifts, subtitles, or price rises
for a part of a list.</p>

<h3 id="counting-with-a-hash-map">Which Days Add Up to Ten?</h3>
<p>Back to the shop. Are there days in a row on which it sold exactly $10$? Two totals must differ by $10$. So go down the column, and at each
total ask whether you have already seen one that is $10$ less:</p>
<table class="steps">
<thead><tr><th>total</th><th>10 less</th><th>seen?</th></tr></thead>
<tbody>
<tr><td>0</td><td>−10</td><td>no</td></tr>
<tr><td>3</td><td>−7</td><td>no</td></tr>
<tr><td>8</td><td>−2</td><td>no</td></tr>
<tr><td>10</td><td>0</td><td class="result">yes</td></tr>
<tr><td>16</td><td>6</td><td>no</td></tr>
<tr><td>20</td><td>10</td><td class="result">yes</td></tr>
<tr><td>27</td><td>17</td><td>no</td></tr>
</tbody>
</table>
<p>So there are two answers, $3 + 5 + 2$ from Monday to Wednesday and $6 + 4$ on Thursday and Friday.</p>
<p><b>Keep the totals that you have seen in a hash map,</b> and count how often each one came. Then you go through the list once and don't try every start
with every end. For $100{,}000$ days that is $100{,}000$ steps and not five billion.</p>
<p>It also works when some numbers are negative, such as payments from an account. There a
<a href="../sliding-window/index.html">sliding window</a> fails. You can also count brackets with it, $+1$ for
an opening one and $-1$ for a closing one. If the total is the same at two places, there are as many of one kind as of the other between them.</p>

<h3 id="two-dimensions">On a Grid</h3>
<p>Now add up a part of a table. How much is in the red square?</p>
<img src="img/grid.svg" alt="a table with the rows 1 2 3, 4 5 6 and 7 8 9; the square of 5, 6, 8 and 9 at the bottom right is everything, 45, minus the top row, 6, minus the left column, 12, plus the corner 1 that was taken away twice, which makes 28" style="display: block; width: 95%; margin: 2em auto;"/>
<p>Take everything, $45$. Take away the row above, $6$, and the column on the left, $12$. The $1$ in the corner was in both, so it has been taken away
twice. Put it back once: $45 - 6 - 12 + 1 = 28$, and that is $5 + 6 + 8 + 9$.</p>
<p>All four numbers are totals that start in the top left corner. Compute one for every cell once, and then any rectangle takes four
look-ups, however large it is.</p>
<p><b>What is it good for?</b> To blur a photo you need the average around every pixel. With these totals a wide blur takes no longer than a narrow
one. Franklin Crow used them for textures in 1984, and in 2001 Paul Viola and Michael Jones found faces with them, fast enough for video.</p>

<h3 id="what-goes-wrong">What Goes Wrong</h3>
<p>The extra column is the wrong tool in three cases:</p>
<ul>
<li><b>A number changes.</b> Then all the totals after it are wrong. If that happens often, take a
<a href="../fenwick-tree/index.html">Fenwick Tree</a>, which can do both in a few steps.</li>
<li><b>You want the smallest number, not the sum.</b> That doesn't work, because you can't take a part away again. The best day up to Friday says
nothing about Tuesday to Friday. You need a <a href="../segment-tree/index.html">Segment Tree</a>.</li>
<li><b>The totals get huge.</b> With decimals, the difference of two huge totals loses its last digits.
<a href="../kahan-summation/index.html">Kahan Summation</a> helps. With whole numbers, make sure that the largest total fits.</li>
</ul>
<p>Other posts use the extra column as a tool. <a href="../alias-method/index.html">Alias Method</a> starts from it, and
<a href="../divide-and-conquer-dp/index.html">Divide and Conquer DP Optimisation</a> asks it for costs.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>totals(a) {
  P[0] <- 0
  for i in 0..n-1: P[i + 1] <- P[i] + a[i]
}

# a[l] + ... + a[r - 1]
sum(l, r) = P[r] - P[l]

# add v to a[l] ... a[r - 1], then the next one
add(l, r, v) { D[l] <- D[l] + v; D[r] <- D[r] - v }

# at the end, once
finish() {
  s <- 0
  for i in 0..n-1 { s <- s + D[i]; a[i] <- s }
}

# how many stretches add up to k?
count(a, k) {
  seen <- {0: 1}; total <- 0; answer <- 0
  for x in a {
    total <- total + x
    answer <- answer + seen[total - k]
    seen[total] <- seen[total] + 1
  }
  return answer
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the shop's week. The items are counted from $0$, so Tuesday to Friday is from $1$ up to, but
without, $5$. The blue totals are the two that count. You can also add something to whole stretches, and look
for days that add up to a number.</p>
'''
demo_js = ESC + r'''

let psA = [], psP = [];
function psNums(id) { return document.getElementById(id).value.split(/[\s,]+/).filter(Boolean).map(Number); }
function psDraw(l, r) {
    const n = psA.length, C = Math.min(44, 520 / (n + 1)), W = (n + 1) * C + 40;
    let svg = '<svg viewBox="0 0 ' + W + ' 96" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    const cell = (x, y, v, hot, col) => '<rect x="' + x + '" y="' + y + '" width="' + (C - 3) + '" height="24" fill="' + (hot ? col : 'none') + '" fill-opacity="0.2" stroke="' + (hot ? col : 'gray') + '" stroke-opacity="' + (hot ? 1 : 0.5) + '"/><text x="' + (x + (C - 3) / 2) + '" y="' + (y + 16) + '" text-anchor="middle" font-size="' + Math.min(12, C / 3) + '" fill="currentColor">' + v + '</text>';
    svg += '<text x="20" y="34" text-anchor="end" font-size="12" fill="gray">a</text><text x="20" y="80" text-anchor="end" font-size="12" fill="gray">P</text>';
    psA.forEach((v, i) => svg += cell(30 + C / 2 + i * C, 18, v, i >= l && i < r, 'red'));
    psP.forEach((v, i) => svg += cell(30 + i * C, 64, v, i === l || i === r, 'blue'));
    document.getElementById('psfig').innerHTML = svg + '</svg>';
}
function psLoad() {
    psA = psNums('psa');
    if (psA.some(v => !isFinite(v))) { document.getElementById('psout').textContent = 'Numbers only.'; return false; }
    psP = prefixSums(psA); return true;
}
function psQuery() {
    if (!psLoad()) return;
    const n = psA.length, l = Math.max(0, Math.min(n, Math.floor(+document.getElementById('psl').value) || 0)), r = Math.max(l, Math.min(n, Math.floor(+document.getElementById('psr').value) || 0));
    psDraw(l, r);
    document.getElementById('psout').textContent = 'From ' + l + ' to before ' + r + ': P[' + r + '] − P[' + l + '] = ' + psP[r] + ' − ' + psP[l] + ' = ' + rangeSum(psP, l, r) + '.';
}
function psAdds() {
    if (!psLoad()) return;
    const n = psA.length, ups = document.getElementById('psu').value.split(',').map(s => s.trim().split(/\s+/).map(Number)).filter(u => u.length === 3 && u.every(isFinite));
    const clean = ups.map(([l, r, v]) => [Math.max(0, Math.min(n, Math.floor(l))), Math.max(0, Math.min(n, Math.floor(r))), v]).filter(([l, r]) => l < r);
    const add = applyRangeAdds(n, clean), D = new Array(n + 1).fill(0);
    clean.forEach(([l, r, v]) => { D[l] += v; D[r] -= v; });
    psA = psA.map((x, i) => x + add[i]); psP = prefixSums(psA);
    document.getElementById('psa').value = psA.join(' ');
    psDraw(-1, -1);
    document.getElementById('psout').textContent = 'The notes are ' + D.join(' ') + '. Their running total was added to the numbers, which are now ' + psA.join(' ') + '.';
}
function psCount() {
    if (!psLoad()) return;
    const k = +document.getElementById('psk').value, c = countSubarraysWithSum(psA, k);
    const found = [];
    for (let l = 0; l < psA.length && found.length < 8; l++) for (let r = l + 1; r <= psA.length && found.length < 8; r++) if (psP[r] - psP[l] === k) found.push(psA.slice(l, r).join(' + ').replace(/\+ -/g, '− '));
    psDraw(-1, -1);
    document.getElementById('psout').textContent = c + ' stretch' + (c === 1 ? '' : 'es') + ' add' + (c === 1 ? 's' : '') + ' up to ' + k + (found.length ? ': ' + found.join(', ') + (c > found.length ? ' …' : '') : '') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>sold <input id="psa" size="36" value="3 5 2 6 4 7"/></label><br/>
  <label>from <input id="psl" size="3" value="1"/></label>
  <label>to before <input id="psr" size="3" value="5"/></label>
  <button onClick="psQuery()">How much?</button><br/>
  <label>add (from, to before, how much) <input id="psu" size="16" value="1 4 5, 3 6 2"/></label>
  <button onClick="psAdds()">Add</button><br/>
  <label>adds up to <input id="psk" size="3" value="10"/></label>
  <button onClick="psCount()">Which stretches?</button>
  <div id="psfig"></div>
  <p id="psout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/964965.808600">Summed-Area Tables for Texture Mapping</a> - Crow (1984), the two-dimensional version.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/CVPR.2001.990517">Rapid Object Detection Using a Boosted Cascade of Simple Features</a> - Viola and Jones (2001), the integral image.</li>',
 '<li>Prefix Sums and Their Applications - Blelloch (1990), Carnegie Mellon technical report CMU-CS-90-190, the parallel scan.</li>',
]
page('prefix-sums/index.html', 'Prefix Sums and Difference Arrays', body, 'cores/prefix-sums.js', demo_js, demo_html, 'psQuery();', further)
