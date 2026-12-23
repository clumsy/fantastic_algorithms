import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>How many visitors were in the museum at the busiest moment? You don't need to look at
any single one of them. Stand at the door with a counter, add one when somebody comes in
and take one off when somebody leaves. The highest number is the answer. And whenever the
counter shows zero, nobody was there.</p>
<p>This post describes a handful of questions about intervals on a line that one sweep answers: the total length covered by their union, the
merged list of non-overlapping pieces, the largest number of intervals that share a point, and the fewest points that hit every interval.</p>
<p>Booking
systems ask how many rooms a day's meetings need, calendars merge busy times, genome tools merge overlapping reads, and logs add up the time a server
was down. Klee asked in 1977 how fast the union's length can be computed; the answer, $O(n \log n)$ by sorting, is optimal (Fredman and Weide, 1978), and <a href="../rectangle-union/index.html">Area of a Union of Rectangles</a> is the same sweep one dimension up.</p>
<p>I like these because the same few lines, a sort and a
counter, solve every one of them.</p>

<h3 id="one-sweep">One Sweep</h3>
<p>Turn every interval $[l, r]$ into two events, $+1$ at $l$ and $-1$ at $r$, and sort them by position, with starts before ends at equal positions so
that intervals that touch count as overlapping. Sweeping through them keeps a count of the intervals covering the current position. The union is the set
of positions where the count is positive.</p>
<p>Take $[1, 4]$, $[2, 6]$ and $[8, 9]$. The count goes $1$ at $1$, $2$ at $2$, $1$ at $4$, $0$ at $6$, then $1$ at $8$
and $0$ at $9$. So the union is $[1, 6]$ and $[8, 9]$, of length $6$, and at most two overlap.</p>
<p>Each time the count rises from $0$ a piece starts, and each time it falls back to $0$ the piece ends, which gives
both the merged pieces and, summed, the length. The largest value of the count is the largest number of intervals that overlap, the number of meeting rooms
needed:</p>
<img src="img/sweep.svg" alt="seven intervals above a line, and below them the count of intervals covering each position, a step function rising at left ends and falling at right ends; the three stretches where it is positive form the union, of total length 15, and its maximum, 3, is marked" style="display: block; width: 85%; margin: 2em auto;"/>
<p>Sorting costs $O(n \log n)$ and the sweep $O(n)$. In the demo's tests every answer matched a count over a fine grid on $3{,}000$ random sets of
intervals, including empty intervals and intervals sharing endpoints.</p>

<h3 id="the-fewest-stabbing-points">The Fewest Stabbing Points</h3>
<p>To place the fewest points so that every interval contains one, the rule of <a href="../greedy-exchange/index.html">Greedy Algorithms and Exchange Arguments</a> is to sort the intervals by
their right ends and, whenever an interval contains no point yet, put a point at its right end. Some optimal solution has a point in the first interval;
moving that point to the interval's right end still hits it and can only hit more of the later ones, which all end further right; repeating the argument
shows the greedy choice is optimal. The tests confirm it against all subsets of right ends. The number of points equals the largest number of pairwise
disjoint intervals, a duality between packing and covering that the same greedy proves.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>sweep(intervals) {
  E <- (l, +1) and (r, -1) for every [l, r], sorted by position, +1 first at ties
  count <- 0
  for (x, d) in E {
    if d = +1 and count = 0: start <- x               # a merged piece begins
    count <- count + d; depth <- max(depth, count)
    if d = -1 and count = 0: output [start, x]          # and ends; length += x - start
  }
}

stab(intervals) {
  sort by right end; last <- -infinity
  for [l, r]: if l > last: last <- r; output r
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Random meetings during a day, as intervals. The demo merges them, adds up the time covered, finds how many rooms they need and when the busiest moment
is, and places the fewest checks that see every meeting.</p>
'''
demo_js = ESC + r'''

let ivI = [];
function ivNew(n) { ivI = Array.from({ length: n }, () => { const l = 8 * 60 + Math.floor(Math.random() * 16) * 30, d = 30 * (1 + Math.floor(Math.random() * 4)); return [l, Math.min(l + d, 18 * 60)]; }).sort((a, b) => a[0] - b[0]); ivDraw(); }
function ivDraw() {
    const W = 520, row = 12, H = 60 + ivI.length * row, X = m => 20 + (m - 480) / 600 * (W - 40), hm = m => String(Math.floor(m / 60)).padStart(2, '0') + ':' + String(m % 60).padStart(2, '0');
    const M = mergeIntervals(ivI), mo = maxOverlap(ivI), S = stabbingPoints(ivI);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="meetings as intervals">';
    for (let h = 8; h <= 18; h += 2) svg += '<line x1="' + X(h * 60) + '" y1="10" x2="' + X(h * 60) + '" y2="' + (H - 20) + '" stroke="#999999" stroke-opacity="0.3"/><text x="' + X(h * 60) + '" y="' + (H - 6) + '" text-anchor="middle" font-size="11" fill="gray">' + h + ':00</text>';
    ivI.forEach(([l, r], k) => svg += '<line x1="' + X(l) + '" y1="' + (20 + k * row) + '" x2="' + X(r) + '" y2="' + (20 + k * row) + '" stroke="currentColor" stroke-width="5"/>');
    M.forEach(([l, r]) => svg += '<line x1="' + X(l) + '" y1="' + (H - 30) + '" x2="' + X(r) + '" y2="' + (H - 30) + '" stroke="#2962ff" stroke-width="6"/>');
    S.forEach(p => svg += '<line x1="' + X(p) + '" y1="12" x2="' + X(p) + '" y2="' + (H - 36) + '" stroke="darkgreen" stroke-dasharray="3,3"/>');
    if (mo.at !== null) svg += '<line x1="' + X(mo.at) + '" y1="12" x2="' + X(mo.at) + '" y2="' + (H - 36) + '" stroke="#d63031" stroke-width="2"/>';
    document.getElementById('ivfig').innerHTML = svg + '</svg>';
    const len = unionLength(ivI);
    document.getElementById('ivnote').textContent = ivI.length + (ivI.length === 1 ? ' meeting' : ' meetings') + ', merged into ' + M.length + (M.length === 1 ? ' busy stretch' : ' busy stretches') + ' (blue) covering ' + Math.floor(len / 60) + ' h ' + (len % 60) + ' min. They need ' + mo.depth + (mo.depth === 1 ? ' room' : ' rooms') + ', all busy at ' + hm(mo.at) + ' (red); ' + S.length + (S.length === 1 ? ' check (green) sees' : ' checks (green) see') + ' every meeting.';
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="ivNew(8)">8 meetings</button> <button onClick="ivNew(20)">20 meetings</button> <button onClick="ivNew(40)">40 meetings</button>
  <div id="ivfig"></div>
  <p id="ivnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/geometry/length-of-segments-union.html">Length of the Union of Segments</a> - cp-algorithms (e-maxx).</li>',
 '<li><a rel="external" href="https://doi.org/10.2307/2318871">Can the Measure of ∪[aᵢ, bᵢ] Be Computed in Less Than O(n log n) Steps?</a> - Klee (1977), American Mathematical Monthly.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/0201013">Algorithms for Minimum Coloring, Maximum Clique, Minimum Covering by Cliques, and Maximum Independent Set of a Chordal Graph</a> - Gavril (1972), SIAM Journal on Computing: the interval-graph results behind these greedy answers.</li>',
]
page('union-of-intervals/index.html', 'Unions of Intervals', body, 'cores/union-of-intervals.js', demo_js, demo_html, 'ivNew(20);', further)
