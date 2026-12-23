import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>How much did the shop sell from day $40$ to day $90$? And from day $12$
to day $300$? You could add up the days each time. Or you keep one extra
column in your book, the total since the first day. Then every such question
is one subtraction.</p>
<p>This post describes prefix sums and their inverse, difference arrays.
After one $O(n)$ pass, the sum of any range of an array costs one
subtraction.</p>
<p>The idea is older than computers: tables of cumulative
totals and running balances are the same thing. In computing it turns
up under many names: the <em>scan</em> of parallel programming, the
<em>summed-area table</em> of computer graphics, the cumulative
distribution of a sampler. Posts on this site read range costs from
prefix sums in <a href="../divide-and-conquer-dp/index.html">Divide and Conquer DP Optimisation</a> and <a href="../knuth-optimization/index.html">Knuth's Optimisation</a>, binary-search them for the usual sampler that <a href="../alias-method/index.html">Alias Method</a> improves on, and keep them up to date under changes in <a href="../fenwick-tree/index.html">Fenwick Trees</a>.</p>
<p>I like how much one
subtraction buys.</p>

<h3 id="range-sums">Range Sums</h3>
<p>Let $P[0] = 0$ and $P[i+1] = P[i] + a[i]$, so $P[i]$ is the sum of the
first $i$ items and $P$ is one longer than $a$. The sum of the half-open
range $a[l..r)$ is $P[r] - P[l]$: both include everything before $l$, and
the difference keeps the rest. Starting at $P[0] = 0$ means an empty
range or a range starting at $0$ needs no special case:</p>
<img src="img/sums.svg" alt="the array 3, -1, 4, 1, -5, 9, 2, 6 with prefix sums 0, 3, 2, 6, 7, 2, 11, 13, 19 drawn between its cells; the range a[2..6) sums to P[6] - P[2] = 11 - 2 = 9. Below, a difference array D = 0, 5, 0, 2, -5, 0, 0, -2, 0 for adding 5 to a[1..4) and 2 to a[3..7), whose running sum is 0, 5, 5, 7, 2, 2, 2, 0" style="display: block; width: 85%; margin: 2em auto;"/>
<p>Any operation that can be undone works the same way: XOR, sums modulo
$m$, or products when nothing is zero. The minimum cannot be undone, so
range minima need a sparse table or a segment tree. With floating point,
$P[r] - P[l]$ subtracts two large totals that may share many leading
digits, and it loses the accuracy that
<a href="../kahan-summation/index.html">Kahan Summation</a> protects.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>The mile markers along a road are prefix sums. Each marker says how far
it is from the start of the road, so the length of any trip is the marker
where it ends minus the marker where it starts. No one adds up the
stretches between towns. An odometer and a bank balance work the same way.
The reading at the end minus the reading at the start gives the distance or
the net amount for that period. Difference arrays reverse the idea: to
close a stretch of road, put a "closed" sign at its start and an "open"
sign at its end, and a driver knows the state of the road by the last sign
passed:</p>
<img src="img/markers.svg" alt="a road through towns A to G with gaps 3, 5, 2, 6, 4, 7; green signs show the distance from A, 0, 3, 8, 10, 16, 20, 27; the trip from B to F is highlighted and is 20 minus 3 = 17" style="display: block; width: 90%; margin: 2em auto;"/>

<h3 id="difference-arrays">Difference Arrays</h3>
<p>The reverse problem: many updates "add $v$ to every item in
$a[l..r)$", then read the array once. Record each update in a
<em>difference array</em> $D$ as $D[l] \mathrel{+}= v$ and
$D[r] \mathrel{-}= v$, then take its prefix sums: the running total picks
up $v$ at $l$ and drops it again at $r$. That is $O(1)$ per update and
$O(n)$ at the end, instead of $O(r - l)$ per update. Differences and
prefix sums undo each other, like differentiation and integration.
Taking prefix sums of $D$ gives $a$, and the differences of $P$ give $a$
back.</p>

<h3 id="two-dimensions">Two Dimensions</h3>
<p>For a grid, let $S[i][j]$ be the sum of the rectangle of rows before
$i$ and columns before $j$. Inclusion-exclusion builds it in one pass,
$S[i+1][j+1] = g[i][j] + S[i][j+1] + S[i+1][j] - S[i][j]$, and gives any
rectangle's sum from its four corners:
$S[r_1][c_1] - S[r_0][c_1] - S[r_1][c_0] + S[r_0][c_0]$. Take the large
rectangle, cut off the part above and the part on the left. The corner where
these two overlap has been cut off twice, so add it back once.</p>
<p>This is the
summed-area table that Frank Crow introduced for texture filtering in
1984, and that the Viola-Jones face detector used in 2001 to evaluate
thousands of rectangle features per window in constant time each.</p>

<h3 id="counting-with-a-hash-map">Counting with a Hash Map</h3>
<p>A range $a[l..r)$ sums to $k$ exactly when $P[r] - P[l] = k$. So to
count the subarrays with sum $k$, walk $r$ from left to right, keep a
hash map of how often each prefix sum has occurred so far, and add the
count of $P[r] - k$. That is $O(n)$ and works with negative numbers, where
<a href="../sliding-window/index.html">Sliding Windows with k Distinct Values</a> fails because
extending a window no longer only increases its sum. The same move finds
the longest balanced stretch of brackets or of $0$s and $1$s: map each
item to $\pm 1$ and look for equal prefix sums.</p>
<p>The demo's code matched direct summation on $18{,}000$ random range
and rectangle queries, and applying each update directly for difference
arrays. The one-pass count of subarrays with sum $k$ matched checking all
pairs on $300$ arrays with negative values.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>prefix(a) { P[0] <- 0; for i in 0..n-1: P[i+1] <- P[i] + a[i] }
range_sum(l, r) = P[r] - P[l]                  # a[l] + ... + a[r-1]

range_add(l, r, v) { D[l] <- D[l] + v; D[r] <- D[r] - v }
finish() { s <- 0; for i in 0..n-1: s <- s + D[i]; a[i] <- s }

count_sum_k(a, k) {
  seen <- {0: 1}; p <- 0; count <- 0
  for x in a { p <- p + x; count <- count + seen[p - k]; seen[p] <- seen[p] + 1 }
  return count
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter an array and query any range, apply range
additions through a difference array, and count the subarrays with a
given sum.</p>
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
    document.getElementById('psout').textContent = 'Sum of a[' + l + '..' + r + ') = P[' + r + '] − P[' + l + '] = ' + psP[r] + ' − ' + psP[l] + ' = ' + rangeSum(psP, l, r) + '.';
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
    document.getElementById('psout').textContent = clean.length + ' update' + (clean.length === 1 ? '' : 's') + ' recorded in D = ' + D.join(' ') + ' and applied by one running sum; the array is now ' + psA.join(' ') + '.';
}
function psCount() {
    if (!psLoad()) return;
    const k = +document.getElementById('psk').value, c = countSubarraysWithSum(psA, k);
    const found = [];
    for (let l = 0; l < psA.length && found.length < 8; l++) for (let r = l + 1; r <= psA.length && found.length < 8; r++) if (psP[r] - psP[l] === k) found.push('[' + l + ', ' + r + ')');
    psDraw(-1, -1);
    document.getElementById('psout').textContent = c + ' subarray' + (c === 1 ? '' : 's') + ' sum to ' + k + (found.length ? ': ' + found.join(' ') + (c > found.length ? ' …' : '') : '') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>array <input id="psa" size="36" value="3 -1 4 1 -5 9 2 6"/></label><br/>
  <label>l <input id="psl" size="3" value="2"/></label>
  <label>r <input id="psr" size="3" value="6"/></label>
  <button onClick="psQuery()">Range sum</button><br/>
  <label>updates (l r v, …) <input id="psu" size="20" value="1 4 5, 3 7 2"/></label>
  <button onClick="psAdds()">Apply</button><br/>
  <label>k <input id="psk" size="3" value="5"/></label>
  <button onClick="psCount()">Count subarrays with sum k</button>
  <div id="psfig"></div>
  <p id="psout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/964965.808600">Summed-Area Tables for Texture Mapping</a> - Crow (1984), the two-dimensional version.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/CVPR.2001.990517">Rapid Object Detection Using a Boosted Cascade of Simple Features</a> - Viola and Jones (2001), the integral image.</li>',
 '<li>Prefix Sums and Their Applications - Blelloch (1990), Carnegie Mellon technical report CMU-CS-90-190, the parallel scan.</li>',
]
page('prefix-sums/index.html', 'Prefix Sums and Difference Arrays', body, 'cores/prefix-sums.js', demo_js, demo_html, 'psQuery();', further)
