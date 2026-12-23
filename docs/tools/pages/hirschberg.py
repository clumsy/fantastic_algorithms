import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two sequences of 100,000 characters fit in a fraction of a megabyte.
The table that compares them has $10^{10}$ cells and takes tens of
gigabytes, and nearly all of it is kept for one purpose: to find the way
back at the end. Can you find the way without the table?</p>
<p>Hirschberg's algorithm can. It finds an optimal alignment of two
strings, not just its cost, in $O(mn)$ time and only $O(m + n)$ memory.
The textbook dynamic program for edit distance or
sequence alignment fills an $(m + 1) \times (n + 1)$ table and walks back
through it to recover the alignment. Computing only
the cost needs just two rows, but the walk back needs the whole table.
Hirschberg's divide and conquer gets the alignment from two-row passes,
for about twice the work. Hirschberg published it in 1975 for the longest
common subsequence. Myers and Miller adapted it to biological sequence
alignment in 1988, and it is used in DNA and protein aligners and in
diff tools. I like it because it recovers a path through a table it
never stores.</p>

<h3 id="the-table">The Table</h3>
<p>Let $D[i][j]$ be the edit distance between the first $i$ characters of
$a$ and the first $j$ of $b$: the fewest insertions, deletions and
substitutions turning one into the other. Then $D[i][0] = i$,
$D[0][j] = j$, and
$$D[i][j] = \min\big(D[i-1][j] + 1,\; D[i][j-1] + 1,\; D[i-1][j-1] + [a_i \ne b_j]\big).$$
An alignment is a path through the grid from the top left to the bottom
right, with steps down (delete from $a$), right (insert from $b$) and
diagonal (match or substitute), and its cost is the sum of the steps.
Row $i$ depends only on row $i - 1$, so the last row, and with it the
distance, needs $O(n)$ memory.</p>

<h3 id="split-in-the-middle">Split in the Middle</h3>
<p>You are looking for the quickest way across a country with a river
through the middle. Ask only one thing: at which bridge do you cross? For
every bridge, add the time from the start to it and the time from it to
the goal. The smallest sum names the bridge, and two shorter journeys are
left to plan.</p>
<p>Every path crosses the middle row $i^* = \lfloor m / 2 \rfloor$
somewhere, at some column $k$. The best path through $(i^*, k)$ costs
the distance from $a[0..i^*)$ to $b[0..k)$, plus the distance from
$a[i^*..m)$ to $b[k..n)$. The first numbers, for all $k$ at once, are the
last row of the forward pass over the top half. The second are the last
row of the same pass run on the bottom half with both strings reversed.
Two passes, each with two rows of memory, and the $k$ with the smallest
sum is where an optimal path crosses the middle.</p>
<p>In the figure below, the middle row comes after DYN. Crossing at column
$1$ turns DYN into D and AMIC into RAMATIC, which costs $2 + 3 = 5$.
Crossing at column $2$ turns DYN into DR and AMIC into AMATIC, which costs
$2 + 2 = 4$, and no column is cheaper.</p>
<p>That splits the problem into two independent ones: align the top
half of $a$ with $b[0..k)$, and the bottom half with $b[k..n)$. Recurse
on each until $a$ has one character (match it to an equal character of
$b$ if there is one) or a string is empty. Concatenate the results.</p>
<img src="img/grid.svg" alt="the edit distance grid of DYNAMIC against DRAMATIC with nested shaded rectangles for the subproblems, red split points on the path, and the alignment D Y N A M - - I C over D - R A M A T I C, distance 4" style="display: block; width: 60%; margin: 2em auto;"/>

<h3 id="why-it-costs-only-twice">Why It Costs Only Twice as Much</h3>
<p>The passes at the top level cover the whole $m \times n$ grid. The two
subproblems have $m/2$ rows each and widths $k$ and $n - k$, so together
they cover $mn/2$ cells, whatever $k$ is. The next level covers $mn/4$,
and so on: $mn (1 + 1/2 + 1/4 + \dots) = 2mn$. Memory is the two rows of
the current pass plus the recursion stack, $O(n + \log m)$, and the
output. The same idea works for any alignment scoring that is computed
row by row, including affine gap penalties with a little more care
at the split. It also gives linear-space longest common subsequence and
diff.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>last_row(a, b) {                     # D[|a|][0..|b|] with two rows
  prev <- [0, 1, ..., |b|]
  for i in 1 .. |a|: cur[0] <- i; cur[j] <- min(prev[j] + 1, cur[j-1] + 1, prev[j-1] + [a_i != b_j]); prev <- cur
  return prev
}

hirschberg(a, b) {
  if a or b is empty: return insertions or deletions
  if |a| = 1: match a to an equal character of b if any, insert the rest
  mid <- floor(|a| / 2)
  F <- last_row(a[0..mid), b)
  B <- last_row(reverse(a[mid..)), reverse(b))
  k <- the j minimising F[j] + B[|b| - j]
  return hirschberg(a[0..mid), b[0..k)) + hirschberg(a[mid..), b[k..))
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type two strings, up to 24 characters each, and step through the
splits. Each step shows the current subproblem outlined in red, its
middle row, and for every column the sum of the forward and backward
distances there, with the smallest in red. The last step draws the
alignment. The counts compare the cells the full table would store with
what Hirschberg's passes keep.</p>
'''
demo_js = ESC + r'''

const HB_CODE = ['start with the whole grid', 'F, B <- the forward and backward passes', 'cross the middle row at k minimising F[k] + B[n - k]', 'recurse on the two smaller grids', 'concatenate: the alignment'];
let hbPlayer = null, hbA = '', hbB = '';
function hbDraw(f) {
    const m = hbA.length, n = hbB.length, S = Math.max(18, Math.min(30, Math.floor(440 / Math.max(m, n, 1)))), L = 36, T = 22;
    const gx = j => L + j * S, gy = i => T + i * S;
    let svg = '<svg viewBox="0 0 ' + (L + n * S + 20) + ' ' + (T + m * S + 20) + '" width="' + (L + n * S + 20) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the edit distance grid and the subproblems">';
    f.done.forEach(s => svg += '<rect x="' + gx(s.c0) + '" y="' + gy(s.r0) + '" width="' + (s.c1 - s.c0) * S + '" height="' + (s.r1 - s.r0) * S + '" fill="#999999" fill-opacity="0.18" stroke="#999999"/>');
    for (let i = 0; i <= m; i++) svg += '<line x1="' + gx(0) + '" y1="' + gy(i) + '" x2="' + gx(n) + '" y2="' + gy(i) + '" stroke="#999999" stroke-opacity="0.35" stroke-width="0.5"/>';
    for (let j = 0; j <= n; j++) svg += '<line x1="' + gx(j) + '" y1="' + gy(0) + '" x2="' + gx(j) + '" y2="' + gy(m) + '" stroke="#999999" stroke-opacity="0.35" stroke-width="0.5"/>';
    hbB.split('').forEach((ch, j) => svg += '<text x="' + (gx(j) + S / 2) + '" y="' + (T - 6) + '" text-anchor="middle" font-size="12">' + escapeHtml(ch) + '</text>');
    hbA.split('').forEach((ch, i) => svg += '<text x="' + (L - 18) + '" y="' + (gy(i) + S / 2 + 4) + '" text-anchor="middle" font-size="12">' + escapeHtml(ch) + '</text>');
    if (f.cur) {
        const s = f.cur;
        svg += '<rect x="' + gx(s.c0) + '" y="' + gy(s.r0) + '" width="' + (s.c1 - s.c0) * S + '" height="' + (s.r1 - s.r0) * S + '" fill="none" stroke="red" stroke-width="2"/>';
        svg += '<line x1="' + gx(s.c0) + '" y1="' + gy(s.mid) + '" x2="' + gx(s.c1) + '" y2="' + gy(s.mid) + '" stroke="red" stroke-dasharray="4,3"/>';
        s.sums.forEach((v, j) => svg += '<text x="' + gx(s.c0 + j) + '" y="' + (gy(s.mid) - 4) + '" text-anchor="middle" font-size="11" fill="' + (s.c0 + j === s.k ? 'red' : 'gray') + '">' + v + '</text>');
        svg += '<circle cx="' + gx(s.k) + '" cy="' + gy(s.mid) + '" r="4.5" fill="red"/>';
    }
    f.points.forEach(([r, c]) => svg += '<circle cx="' + gx(c) + '" cy="' + gy(r) + '" r="3" fill="red"/>');
    if (f.path) svg += '<polyline points="' + f.path.map(([i, j]) => gx(j) + ',' + gy(i)).join(' ') + '" fill="none" stroke="blue" stroke-width="2.5"/>';
    svg += '</svg>';
    if (f.pairs) svg += '<pre class="hbalign">' + escapeHtml(f.pairs.map(p => p[0]).join(' ')) + '\n' + escapeHtml(f.pairs.map(p => p[1]).join(' ')) + '</pre>';
    return svg;
}
function hbRun() {
    hbA = document.getElementById('hba').value.slice(0, 24); hbB = document.getElementById('hbb').value.slice(0, 24);
    const frames = [], done = [], points = [];
    const pairs = hirschberg(hbA, hbB, s => {
        const a = hbA.slice(s.r0, s.r1), b = hbB.slice(s.c0, s.c1), mid = s.mid - s.r0;
        const F = lastRow(a.slice(0, mid), b), B = lastRow(rev(a.slice(mid)), rev(b)), sums = F.map((v, j) => v + B[b.length - j]);
        frames.push({ line: 2, cur: { ...s, sums }, done: done.slice(), points: points.slice(), note: 'rows ' + s.r0 + '-' + s.r1 + ', columns ' + s.c0 + '-' + s.c1 + ': the path crosses row ' + s.mid + ' at column ' + s.k + ', cost ' + s.cost + ' for this piece' });
        done.push(s); points.push([s.mid, s.k]);
    });
    let i = 0, j = 0; const path = [[0, 0]];
    pairs.forEach(([x, y]) => { if (x !== '-') i++; if (y !== '-') j++; path.push([i, j]); });
    const m = hbA.length, n = hbB.length;
    frames.unshift({ line: 0, cur: null, done: [], points: [], note: hbA.length + ' x ' + hbB.length + ': the full table has ' + (m + 1) * (n + 1) + ' cells; each pass keeps two rows of ' + (n + 1) });
    frames.push({ line: 4, cur: null, done, points, path, pairs, note: 'edit distance ' + alignmentCost(pairs) + ' (the full table agrees: ' + editTable(hbA, hbB)[m][n] + ') after ' + done.length + ' splits' });
    if (!hbPlayer) hbPlayer = new Player(document.getElementById('hbplayer'), { code: HB_CODE, frames: [], draw: hbDraw });
    hbPlayer.load(frames);
    hbPlayer.go(1e9);
}
function hbExample(a, b) { document.getElementById('hba').value = a; document.getElementById('hbb').value = b; hbRun(); }
'''
demo_html = r'''
<script src="../player.js"></script>
<style>.hbalign { font-size: 0.9em; margin: 0.4em 0; }</style>
<div id="demo">
  <label>a <input id="hba" value="DYNAMIC" maxlength="24" size="16" oninput="hbRun()" /></label>
  <label>b <input id="hbb" value="DRAMATIC" maxlength="24" size="16" oninput="hbRun()" /></label>
  <button onClick="hbExample('GATTACAGATTACA', 'GCATGCTAGGATC')">DNA</button>
  <button onClick="hbExample('intention', 'execution')">intention, execution</button>
  <div id="hbplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/360825.360861">A Linear Space Algorithm for Computing Maximal Common Subsequences</a> - Hirschberg (1975).</li>',
 '<li><a rel="external" href="https://doi.org/10.1093/bioinformatics/4.1.11">Optimal Alignments in Linear Space</a> - Myers and Miller (1988), with affine gaps.</li>',
 '<li><a href="../dynamic-programming/index.html#two-sequences">Dynamic Programming, Pattern by Pattern</a> - the two-sequence pattern this saves memory for.</li>',
 '<li><a href="../myers-bit-parallel/index.html">Myers\' Bit-Parallel Edit Distance</a> - the distance alone, a machine word of the table at a time.</li>',
]
page('hirschberg/index.html', "Hirschberg's Algorithm", body, 'cores/hirschberg.js', demo_js, demo_html, 'hbRun();', further)
