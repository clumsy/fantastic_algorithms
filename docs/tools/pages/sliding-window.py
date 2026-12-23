import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You walk along a row of fruit trees with two baskets, and each basket
takes only one kind of fruit. You pick from every tree you pass, and when
you come to a third kind you have to stop. Where should you start to get
the most?</p>
<p>A sliding window with two pointers answers such questions. The version
here is a problem from Dürr and Vie's book: find every largest stretch of a
sequence that contains exactly $k$ distinct values. Trying every start
and end takes $O(n^2)$ windows. Two pointers that only ever move forward
take $O(n)$ steps in total, with a count per value to know how many
distinct values the window holds. The same pattern answers "the longest
substring with at most $k$ distinct characters" and "how many subarrays
have exactly $k$ distinct values", two well-known LeetCode problems, and
it is how network protocols track a window of packets. I'm fond of it
because the proof that it is linear is just that neither pointer ever
moves back.</p>

<h3 id="two-pointers">Two Pointers</h3>
<p>The window is $x[i..j)$. Moving $j$ right takes in one element:
increase its count, and if the count was $0$ the window has one more
distinct value. Moving $i$ right lets one go: decrease its count, and if
it reaches $0$ the window has one fewer. Both are $O(1)$ with a hash map
of counts. For the largest windows with exactly $k$ distinct values,
grow the window while that keeps at most $k$ values: while it holds
fewer than $k$, or while the next element is already inside. If it then
holds exactly $k$, it cannot grow further, and it is reported. Then
shrink it from the left until one value leaves completely, and grow
again:</p>
<img src="img/windows.svg" alt="the string abacbbcdcdbcba with its three largest windows with exactly three distinct letters drawn as bars underneath" style="display: block; width: 80%; margin: 2em auto;"/>

<p>In the figure, $k = 3$. The window first grows to abacbbc. The next
letter, d, would be a fourth, so letters are dropped from the left until
one is gone completely: a, b, and the other a. Now there is room for d,
and the window grows to cbbcdcdbcb, where the last a stops it.</p>

<h3 id="why-each-window-is-found">Why Each Window Is Found</h3>
<p>A largest window $[i, j)$ cannot be extended on the right, because
$x[j]$ would be a $(k + 1)$-th value, nor on the left, for the same
reason. When the left pointer reaches $i$, the window holds the values
of $x[i..j')$ for some $j' \le j$: it has just dropped the last copy of
the value at $i - 1$. Growing then stops exactly at $j$, so $[i, j)$ is
reported. Each pointer moves at most $n$ times, so the scan is $O(n)$,
however many windows there are.</p>
<p>The related counting question has a neat solution. Count the windows
with <em>at most</em> $k$ distinct values: for each right end $j$, take
the smallest $i$ that keeps at most $k$, and every start from $i$ to $j$
works, which adds $j - i + 1$. The windows with exactly $k$ are those
with at most $k$ minus those with at most $k - 1$. On a million random
values out of $50$, the demo's code counted $1{,}250{,}093$ windows with
exactly $10$ distinct values, out of $5 \times 10^{11}$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>windows_k_distinct(x, k) {
  i <- 0; j <- 0; count(v) <- 0 for every v; distinct <- 0
  while j < n {
    while distinct = k: drop x[i]; i <- i + 1        # until a value leaves
    while j < n and (distinct < k or count(x[j]) > 0):
      take x[j]; j <- j + 1                          # grow while at most k
    if distinct = k then report [i, j)
  }
}

count_at_most(x, k) = sum over j of (j - smallest i keeping at most k values + 1)
count_exactly(x, k) = count_at_most(x, k) - count_at_most(x, k - 1)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the two pointers on any string. The window is shaded,
and every largest window with exactly $k$ distinct letters found so far
is drawn underneath.</p>
'''
demo_js = ESC + r'''

const SW_CODE = ['while j < n {', '  while k distinct values inside: drop x[i]; i <- i + 1', '  while at most k values with x[j]: take x[j]; j <- j + 1', '  if exactly k distinct: report [i, j)', 'done: each pointer moved at most n times'];
let swPlayer = null;
function swDraw(f) {
    const x = swPlayer.x, CW = Math.min(30, 680 / Math.max(1, x.length)), X0 = 6, W = X0 * 2 + x.length * CW, rows = f.found.length;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (70 + rows * 16) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the string and the window">';
    [...x].forEach((c, p) => {
        const inside = p >= f.i && p < f.j;
        svg += '<rect x="' + (X0 + p * CW) + '" y="16" width="' + CW + '" height="28" fill="' + (inside ? '#dde6ff' : 'white') + '" stroke="black"/><text x="' + (X0 + p * CW + CW / 2) + '" y="36" text-anchor="middle" font-size="15">' + escapeHtml(c) + '</text>';
        svg += '<text x="' + (X0 + p * CW + CW / 2) + '" y="11" text-anchor="middle" font-size="9" fill="gray">' + p + '</text>';
    });
    svg += '<line x1="' + (X0 + f.i * CW) + '" y1="12" x2="' + (X0 + f.i * CW) + '" y2="48" stroke="blue" stroke-width="3"/><line x1="' + (X0 + f.j * CW) + '" y1="12" x2="' + (X0 + f.j * CW) + '" y2="48" stroke="red" stroke-width="3"/>';
    f.found.forEach(([a, b], r) => svg += '<rect x="' + (X0 + a * CW + 2) + '" y="' + (56 + r * 16) + '" width="' + ((b - a) * CW - 4) + '" height="10" fill="#eef2ff" stroke="blue"/>');
    return svg + '</svg>';
}
function swRun() {
    const x = [...document.getElementById('swx').value.slice(0, 40)], k = Math.max(1, parseInt(document.getElementById('swk').value, 10) || 1), out = document.getElementById('swout');
    if (!x.length) { out.textContent = 'Type a string.'; return; }
    const trace = [], found = windowsKDistinct(x, k, trace), frames = [{ line: 0, i: 0, j: 0, found: [], note: 'the window [0, 0) is empty; i is blue, j red' }], got = [];
    trace.forEach(t => {
        if (t.op === 'report') got.push([t.i, t.j]);
        frames.push({ line: t.op === 'shrink' ? 1 : t.op === 'grow' ? 2 : 3, i: t.i, j: t.j, found: got.slice(),
            note: t.op === 'report' ? 'exactly ' + k + ' distinct and it cannot grow: report [' + t.i + ', ' + t.j + ')' : t.op === 'grow' ? 'take ' + x[t.j - 1] + ': ' + t.dist + ' distinct' : 'drop ' + x[t.i - 1] + ': ' + t.dist + ' distinct' });
    });
    frames.push({ line: 4, i: frames[frames.length - 1].i, j: x.length, found: got.slice(), note: found.length + ' largest window' + (found.length === 1 ? '' : 's') + ' in ' + trace.filter(t => t.op !== 'report').length + ' pointer moves, for a string of length ' + x.length });
    if (!swPlayer) swPlayer = new Player(document.getElementById('swplayer'), { code: SW_CODE, frames: [], draw: swDraw });
    swPlayer.x = x;                                  // read by swDraw
    swPlayer.load(frames);
    const [a, b] = longestAtMostK(x, k);
    out.textContent = 'Windows with exactly ' + k + ' distinct letters: ' + countExactlyK(x, k) + ' in all; the longest with at most ' + k + ' is [' + a + ', ' + b + '), "' + x.slice(a, b).join('') + '".';
}
function swGrowth() {
    growthChart(document.getElementById('swgrowth'), { sizes: [1000, 10000, 100000],
        make: n => Array.from({ length: n }, () => Math.floor(Math.random() * 5)),
        methods: [{ name: 'two pointers', run: x => countExactlyK(x, 5), order: n => n },
                  { name: 'every start', run: x => { let c = 0; for (let i = 0; i < x.length; i++) { const seen = new Set(); for (let j = i; j < x.length; j++) { seen.add(x[j]); if (seen.size === 5) c++; else if (seen.size > 5) break; } } return c; }, order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <label>string <input type="text" id="swx" value="abacbbcdcdbcba" size="30" oninput="swRun()" /></label>
  <label>k <input type="number" id="swk" value="3" min="1" style="width: 3.5em;" oninput="swRun()" /></label>
  <div id="swplayer"></div>
  <p id="swout"></p>
  <p>The growth chart counts the windows with exactly $5$ distinct values in $n$ random values from $0$ to $4$, with two pointers and by trying every start. With only five values no window ever gets a sixth, so trying every start reads all $n(n + 1)/2$ windows: its $O(n^2)$ worst case. On values spread over $20$ it would stop each start early and be only about twice as slow.</p>
  <div id="swgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1017/9781108591928">Competitive Programming in Python: 128 Algorithms to Develop your Coding Skills</a> - Dürr and Vie (2020), where the largest-windows problem comes from.</li>',
 '<li><a rel="external" href="https://leetcode.com/problems/subarrays-with-k-different-integers/">Subarrays with K Different Integers</a> - LeetCode 992, the counting version.</li>',
 '<li><a href="../majority-vote/index.html">Majority Vote and Misra-Gries</a> - another one-pass scan with counters.</li>',
]
page('sliding-window/index.html', 'Sliding Windows with k Distinct Values', body, 'cores/sliding-window.js', demo_js, demo_html, 'swRun(); swGrowth();', further)
