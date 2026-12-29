import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from breakit import break_it
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Version $1$ of your program worked, version $1{,}000$ has a bug. Which
version brought it in? Test version $500$. If it works, the bug came later,
and otherwise earlier. Either way half of the versions are out. After ten
tests you know.</p>
<p>This post describes binary search as most code on this site uses it:
not "is $x$ in the array" but "where does a yes-or-no condition switch
from no to yes". Halving the range each step finds that boundary in
$\lceil \log_2(n + 1) \rceil$ tests, $20$ for a million items.</p>
<p>The idea is
old and the details are famously slippery. Knuth records that the first
published binary search appeared in 1946 but the first one correct for
every array size only in 1962, and in 2006 Joshua Bloch reported that the
binary search in the Java library, like many others, had overflowed for
arrays of more than a billion elements for nine years. Stating the loop as
an invariant makes the details mechanical.</p>
<p>I like it because one loop with
a different condition finds a position in a sorted array, the minimum
capacity that meets a deadline, and the root of an equation.</p>

<h3 id="the-boundary-of-a-predicate">The Boundary of a Predicate</h3>
<p>Let $p(i)$ be a condition on positions $lo \le i &lt; hi$ that is false
on some prefix and true from then on, such as $a[i] \ge x$ in a sorted
array. Keep a half-open range $[lo, hi)$ with the invariant that every
position before $lo$ has $p$ false and every position from $hi$ on has $p$
true; the boundary is somewhere in $[lo, hi]$. Test the middle,
$mid = lo + \lfloor (hi - lo)/2 \rfloor$: if $p(mid)$ holds, the boundary is
at or before $mid$, so set $hi = mid$; otherwise set $lo = mid + 1$. The
range shrinks by at least half each time and the invariant still holds,
so when $lo = hi$ that is the first position where $p$ is true, or $hi$ if
there is none:</p>
<img src="img/steps.svg" alt="lower bound for 7 in the sorted array 1 2 4 4 6 7 7 7 9 11 12 15: four probes, at positions 6, 3, 5 and 4, shrink the range from [0, 12) to [5, 5), with cells known to be less than 7 shaded blue and those at least 7 shaded red; the answer is 5" style="display: block; width: 95%; margin: 2em auto;"/>
<p>Writing the middle as $lo + (hi - lo)/2$ rather than $(lo + hi)/2$ is
Bloch's fix: the sum can overflow a fixed-size integer. The half-open
range removes the usual off-by-one choices: there is no "$hi - 1$", no
"$\le$ or $&lt;$" in the loop condition, and an empty range needs no special
case.</p>

<h3 id="lower-and-upper-bounds">Lower and Upper Bounds</h3>
<p>With $p(i) = a[i] \ge x$ the loop is <em>lower bound</em>, the first
position not less than $x$: where $x$ is, or where it would be inserted.
With $p(i) = a[i] &gt; x$ it is <em>upper bound</em>, one past the last
copy of $x$, and the difference of the two counts the copies. In the
figure's array, $7$ has lower bound $5$ and upper bound $8$, so there are
three of them. Both work
with duplicates, which "return $mid$ when $a[mid] = x$" does not. Posts on
this site use exactly these: <a href="../patience-sorting/index.html">Patience Sorting</a> finds the pile for each card by a lower bound over the pile
tops, <a href="../suffix-array/index.html">Suffix Arrays and LCP</a> finds a
pattern's occurrences as a range of sorted suffixes, and
<a href="../point-in-convex-polygon/index.html">Point in a Convex Polygon in O(log n)</a>
searches the wedges of a fan by angle.</p>

<h3 id="searching-on-the-answer">Searching on the Answer</h3>
<p>The predicate need not come from an array. "A truck of capacity $c$
can ship these packages, in order, within $d$ days" is false for small
$c$ and true for large $c$, and is easy to test greedily for any one $c$.
So the least sufficient capacity is a binary search over $c$ from the
heaviest package to the total weight, with one $O(n)$ greedy test per
probe. The same pattern finds the least time, the largest minimum gap or
the smallest maximum load in many optimisation problems: whenever
checking a guess is easy and the answer is monotone in it.</p>
<p>For a
continuous function with a sign change on $[a, b]$, <em>bisection</em>
halves the interval the same way, gaining one bit of the root per step:
$40$ steps take $\sqrt 2$ from $[1, 2]$ to within $10^{-12}$.</p>
<p>The demo's code matched a linear scan for lower and upper bounds on
$3{,}000$ random sorted arrays with duplicates, never using more than
$\lceil \log_2(n + 1) \rceil$ probes, found every boundary position of a
predicate on arrays up to length $70$, and matched trying every capacity
on $300$ shipping problems.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>partition_point(lo, hi, p) {    # p: false...false true...true
  while lo < hi {
    mid <- lo + (hi - lo) / 2
    if p(mid): hi <- mid
    else: lo <- mid + 1
  }
  return lo                       # first true, or hi
}
lower_bound(a, x) = partition_point(0, n, i -> a[i] >= x)
upper_bound(a, x) = partition_point(0, n, i -> a[i] > x)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter a sorted list and a value, and step through the
search for its lower bound, then try searching on the answer: the least
truck capacity that ships the packages within the given number of days.</p>
<p>Then <em>break it</em>: leave out the $+ 1$. It looks harmless, since the
range still gets smaller at first. What happens when only one place is left?</p>
'''
demo_js = ESC + r'''

let bsSteps = [], bsK = 0, bsA = [], bsX = 0, bsRes = 0, bsBroken = false;
function bsRun() {
    const out = document.getElementById('bsout');
    bsA = document.getElementById('bsa').value.split(/[\s,]+/).filter(Boolean).map(Number); bsX = +document.getElementById('bsx').value;
    if (bsA.some(v => !isFinite(v)) || !isFinite(bsX)) { out.textContent = 'Numbers only.'; return; }
    if (bsA.some((v, i) => i && v < bsA[i - 1])) { out.textContent = 'The list must be sorted for the condition to be monotone.'; return; }
    bsBroken = document.getElementById('bsbreak').checked; bsSteps = []; bsK = 0;
    bsRes = bsBroken ? partitionPointBroken(0, bsA.length, i => bsA[i] >= bsX, bsSteps) : lowerBound(bsA, bsX, bsSteps);       // null: it never ends
    bsDraw();
}
function bsStep(d) { bsK = Math.max(0, Math.min(bsSteps.length, bsK + d)); bsDraw(); }
function bsDraw() {
    const n = bsA.length, C = Math.min(40, 460 / Math.max(1, n)), st = bsSteps[bsK], end = bsSteps[bsSteps.length - 1], hangs = bsRes === null, lo = st ? st.lo : hangs ? end.lo : bsRes, hi = st ? st.hi : hangs ? end.hi : bsRes;
    let svg = '<svg viewBox="0 0 ' + (n * C + 10) + ' 52" width="' + (n * C + 10) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    bsA.forEach((v, i) => {
        const fill = i < lo ? 'blue' : i >= hi ? 'red' : 'none', op = fill === 'none' ? 0 : 0.18;
        svg += '<rect x="' + (5 + i * C) + '" y="6" width="' + (C - 3) + '" height="28" fill="' + fill + '" fill-opacity="' + op + '" stroke="gray" stroke-opacity="0.6"/>';
        if (st && i === st.mid) svg += '<rect x="' + (4 + i * C) + '" y="5" width="' + (C - 1) + '" height="30" fill="none" stroke="' + (st.p ? 'red' : 'blue') + '" stroke-width="2.5"/>';
        svg += '<text x="' + (5 + i * C + (C - 3) / 2) + '" y="25" text-anchor="middle" font-size="12" fill="currentColor">' + v + '</text><text x="' + (5 + i * C + (C - 3) / 2) + '" y="48" text-anchor="middle" font-size="9" fill="gray">' + i + '</text>';
    });
    document.getElementById('bsfig').innerHTML = svg + '</svg>';
    const again = st && bsK && bsSteps[bsK - 1].lo === st.lo && bsSteps[bsK - 1].hi === st.hi;
    document.getElementById('bsout').textContent = hangs && !st ? 'It never ends. Only place ' + end.lo + ' is left, and ' + bsA[end.lo] + ' < ' + bsX + '. So lo ← ' + end.lo + ', where it is already, and the next step is the same again. The program hangs. With mid + 1 the answer would be ' + lowerBound(bsA, bsX) + '.' : st ? 'Step ' + (bsK + 1) + ' of ' + bsSteps.length + ': range [' + st.lo + ', ' + st.hi + '), probe ' + st.mid + ': a[' + st.mid + '] = ' + bsA[st.mid] + (st.p ? ' ≥ ' : ' < ') + bsX + ', so ' + (st.p ? 'hi ← ' + st.mid : 'lo ← ' + (bsBroken ? st.mid : st.mid + 1)) + '.' + (again ? ' The same as before.' : '')
        : 'Done after ' + bsSteps.length + ' probe' + (bsSteps.length === 1 ? '' : 's') + ': the lower bound of ' + bsX + ' is ' + bsRes + (bsRes < n && bsA[bsRes] === bsX ? ', where it is; ' + countEqual(bsA, bsX) + ' cop' + (countEqual(bsA, bsX) === 1 ? 'y' : 'ies') + ' in all.' : ', where it would be inserted.');
}
function bsCap() {
    const w = document.getElementById('bsw').value.split(/[\s,]+/).filter(Boolean).map(Number), d = Math.floor(+document.getElementById('bsd').value), out = document.getElementById('bscap');
    if (!w.length || w.some(v => !(v > 0)) || !(d >= 1)) { out.textContent = 'Positive weights and at least one day.'; return; }
    let probes = 0; const lo = Math.max(...w), hi = w.reduce((a, b) => a + b, 0);
    const c = partitionPoint(lo, hi + 1, cap => { probes++; return daysNeeded(w, cap) <= d; });
    out.textContent = 'Least capacity ' + c + ' (searched ' + lo + ' to ' + hi + ' in ' + probes + ' greedy checks); it ships in ' + daysNeeded(w, c) + ' days, and ' + (c - 1) + ' would need ' + (c > lo ? daysNeeded(w, c - 1) : 'a package split') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>sorted list <input id="bsa" size="40" value="1 2 4 4 6 7 7 7 9 11 12 15"/></label>
  <label>x <input id="bsx" size="4" value="7"/></label>
  <button onClick="bsRun()">Search</button>
  <button onClick="bsStep(-1)">&larr;</button>
  <button onClick="bsStep(1)">&rarr;</button>
  BREAK_IT
  <div id="bsfig"></div>
  <p id="bsout"></p>
  <label>package weights <input id="bsw" size="30" value="3 2 2 4 1 4 7 2 5 1"/></label>
  <label>days <input id="bsd" size="3" value="3"/></label>
  <button onClick="bsCap()">Least capacity</button>
  <p id="bscap"></p>
</div>'''.replace('BREAK_IT', break_it('bsbreak', 'bsRun()', 'else: lo <- mid + 1', 'else: lo <- mid'))
further = [
 '<li>The Art of Computer Programming, Volume 3: Sorting and Searching - Knuth (1973; second edition 1998), section 6.2.1, with the history of binary search.</li>',
 '<li>Extra, Extra - Read All About It: Nearly All Binary Searches and Mergesorts are Broken - Bloch (2006), Google Research blog, the overflow.</li>',
 '<li>Programming Pearls - Bentley (1986), column 4, on writing binary search correctly.</li>',
]
page('binary-search/index.html', 'Binary Search on a Predicate', body, 'cores/binary-search.js', demo_js, demo_html, 'bsRun(); bsCap();', further)
