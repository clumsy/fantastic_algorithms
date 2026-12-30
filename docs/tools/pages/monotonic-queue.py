import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A club keeps every player for five seasons. One day somebody joins who
is younger than you and at least as good. You will never be the best in
the club again, because that player leaves after you do.</p>
<p>The monotonic queue forgets you on the spot. It gives the maximum (or
minimum) of a sliding window in $O(1)$ amortised time per step. Scanning
each window costs $O(k)$ for a window of $k$ values, $O(nk)$ over an
array of $n$; a heap brings that to $O(n \log k)$; the monotonic queue
to $O(n)$. Streaming systems use it for rolling maxima and minima,
image processing for running max and min filters (van Herk's
algorithm reaches the same bound with block prefix maxima), and dynamic programs whose transition takes the best of the
last $k$ states use it to drop a factor of $k$. It is LeetCode problem
239. I like it because it throws values away as soon as they are
provably useless, and that is all it takes.</p>

<h3 id="useless-values">Useless Values</h3>
<p>Suppose the window holds a value $x$ at index $i$ and a value
$y \ge x$ at a later index $j > i$. Every window that still contains $i$
also contains $j$, because $j$ leaves later, so $x$ can never again be the
maximum. It can be forgotten at once. What is left after forgetting all
such values is a sequence of indices whose values strictly decrease from
the oldest to the newest, and its oldest element is the maximum.</p>
<p>Keep that sequence in a double-ended queue. When a value arrives,
pop every value from the back that is not larger than it, then push it.
When the window moves past the index at the front, pop the front. Each
index is pushed once and popped at most once, so a run over $n$ values
costs $O(n)$, even though one arrival can pop many values. Here the
window ends at index 7:</p>
<img src="img/window.svg" alt="twelve bars; a window of five over indices 3 to 7; the bars 9, 6, 5, 1 at indices 3, 5, 6, 7 are in the queue, decreasing, and 3 at index 4 was removed when 6 arrived" style="display: block; width: 60%; margin: 2em auto;"/>

<p>In the figure, $9$ is at the head of the queue. The $3$ lined up behind
it and was thrown out when $6$ came. Then $5$ and $1$ lined up. At the
next step the $9$ is too old and leaves, and the $6$ takes over, unless
the newcomer is larger.</p>

<h3 id="in-a-dynamic-program">In a Dynamic Program</h3>
<p>Many DPs have the form $dp[i] = f(i) + \max_{i - k \le j < i} dp[j]$:
the best of the last $k$ states. Take a subsequence of an array where
consecutive chosen elements are at most $k$ apart, with the largest sum
(LeetCode 1425). Then $dp[i] = a_i + \max\big(0, \max_{i-k \le j < i} dp[j]\big)$,
since a subsequence either starts at $i$ or extends one that ended within
the last $k$ positions. The window here slides over $dp$ itself: compute
$dp[i]$ from the front of the queue, then push it. The same structure
appears in the bounded knapsack, where it turns $O(n W c)$ into
$O(n W)$ for $c$ copies of each item, and in jump games with limited
reach.</p>

<h3 id="any-associative-operation">Any Associative Operation: Two Stacks</h3>
<p>The deque relies on values that can never matter again, which only happens for the minimum and the
maximum. The greatest common divisor of a window has no such values: every number can still change the answer.</p>
<p>A queue built from two stacks handles any associative operation, such as gcd, sums modulo $m$ or products of
matrices. New values go on the <em>back</em> stack, and each entry also stores the operation applied to itself
and everything below it. Values leave from the <em>front</em> stack, whose entries store the operation over
themselves and everything above them, towards the back of the queue. The answer for the whole queue combines
the two tops.</p>
<p>When the front stack runs out, the back stack is moved onto it in one go, recomputing the stored
values on the way, so each value moves once and every operation costs $O(1)$ amortised. For
$12, 18, 24, 9, 27, 36$ with windows of $3$, the gcds are $6, 3, 3, 9$. The demo's code checked gcd, minimum
and an order-sensitive concatenation against brute force on $1{,}000$ random arrays.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>window_max(a, k) {
  Q <- empty deque of indices        # values decrease from front to back
  for i in 0 .. n - 1 {
    while Q not empty and a[back(Q)] <= a[i]: pop_back(Q)
    push_back(Q, i)
    if front(Q) <= i - k: pop_front(Q)
    if i >= k - 1: output a[front(Q)]
  }
}

# two stacks for any associative op; entries are (value, op over the entries under them)
push(v):  B.push((v, op(top(B).agg, v) if B else v))
pop():    if F empty: while B: (v, _) <- B.pop(); F.push((v, op(v, top(F).agg) if F else v))
          return F.pop().value
query():  op(top(F).agg, top(B).agg), or whichever stack is not empty
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the window maximum on a random array. Each step shows
the new value, the values it removes from the back of the queue, the
front leaving the window, and the maxima so far. The growth chart
compares scanning every window with the monotonic queue, for windows of a
quarter of the array.</p>
'''
demo_js = ESC + r'''

const MQ_CODE = ['pop smaller values from the back, push i', 'pop the front if it left the window', 'output the front: the window maximum'];
let mqPlayer = null, mqA = [], mqK = 4;
function mqDraw(f) {
    const a = mqA, n = a.length, BW = Math.min(26, Math.floor(440 / n) - 4), step = BW + 4, B = 170, SC = 140 / Math.max(...a);
    const x = i => 20 + i * step;
    let svg = '<svg viewBox="0 0 480 250" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the array, the window and the queue">';
    if (f.i >= 0) svg += '<rect x="' + (x(Math.max(0, f.i - mqK + 1)) - 3) + '" y="15" width="' + ((Math.min(f.i, mqK - 1)) * step + BW + 6) + '" height="' + (B - 10) + '" fill="none" stroke="#999999" stroke-dasharray="5,2"/>';
    a.forEach((v, i) => {
        const inq = f.live.includes(i), gone = f.popped.includes(i) || f.expired.includes(i), seen = i <= f.i;
        const stroke = inq ? 'blue' : gone ? 'red' : '#999999';
        svg += '<rect x="' + x(i) + '" y="' + (B - v * SC) + '" width="' + BW + '" height="' + v * SC + '" fill="' + (inq ? '#dde6ff' : 'none') + '" stroke="' + stroke + '" stroke-opacity="' + (seen ? 1 : 0.35) + '" stroke-width="' + (inq || gone ? 2 : 1) + '"' + (gone ? ' stroke-dasharray="4,2"' : '') + '/>';
        svg += '<text x="' + (x(i) + BW / 2) + '" y="' + (B - v * SC - 4) + '" text-anchor="middle" font-size="11"' + (seen ? '' : ' fill="gray"') + '>' + v + '</text>';
        if (i === f.front) svg += '<text x="' + (x(i) + BW / 2) + '" y="' + (B + 16) + '" text-anchor="middle" font-size="10" fill="blue">max</text>';
    });
    svg += '<line x1="10" y1="' + B + '" x2="470" y2="' + B + '" stroke="#999999"/>';
    svg += '<text x="10" y="' + (B + 40) + '" font-size="12" fill="gray">maxima: ' + f.out.join(', ') + '</text>';
    svg += '<text x="10" y="' + (B + 60) + '" font-size="12" fill="gray">queue: [' + f.live.map(i => mqA[i]).join(', ') + ']</text>';
    return svg + '</svg>';
}
// the question before a step (player.js)
function mqAsk(f, g) {
    const n = f.live.length;
    if (g.line !== 0 || !n) return null;
    const c = Player.choices(g.popped.length, [0, 1, n], k => k ? f.live.slice(n - k).reverse().map(j => mqA[j]).join(', ') : 'nobody');
    return c && { ...c, q: 'Next comes ' + mqA[g.i] + '. In the queue are ' + f.live.map(j => mqA[j]).join(', ') + '. Who leaves at the back?',
        why: 'Whoever is not larger than ' + mqA[g.i] + ' and came before it can’t be the maximum any more.' };
}

function mqRun() {
    mqK = +document.getElementById('mqk').value;
    const a = mqA, frames = [{ line: 0, i: -1, live: [], popped: [], expired: [], out: [], front: -1, note: 'an empty queue; windows of ' + mqK }];
    let q = [], out = [];
    for (let i = 0; i < a.length; i++) {
        const popped = [];
        while (q.length && a[q[q.length - 1]] <= a[i]) popped.push(q.pop());
        q.push(i);
        frames.push({ line: 0, i, live: q.slice(), popped, expired: [], out: out.slice(), front: -1, note: a[i] + ' arrives at index ' + i + (popped.length ? ' and removes ' + popped.map(j => a[j]).join(', ') + ' from the back' : '; nothing in the queue is smaller') });
        const expired = [];
        if (q[0] <= i - mqK) expired.push(q.shift());
        if (expired.length) frames.push({ line: 1, i, live: q.slice(), popped: [], expired, out: out.slice(), front: -1, note: a[expired[0]] + ' at index ' + expired[0] + ' leaves the window' });
        if (i >= mqK - 1) { out.push(a[q[0]]); frames.push({ line: 2, i, live: q.slice(), popped: [], expired: [], out: out.slice(), front: q[0], note: 'the window ' + (i - mqK + 1) + '..' + i + ' has maximum ' + a[q[0]] + ', at the front' }); }
    }
    const check = windowMax(a, mqK);
    frames[frames.length - 1].note += '; all ' + out.length + ' maxima ' + (JSON.stringify(check) === JSON.stringify(out) ? 'match' : 'DIFFER FROM') + ' windowMax';
    if (!mqPlayer) mqPlayer = new Player(document.getElementById('mqplayer'), { code: MQ_CODE, frames: [], draw: mqDraw, ask: mqAsk });
    mqPlayer.load(frames);
    mqPlayer.go(1e9);
}
function mqRandom() { mqA = Array.from({ length: 16 }, () => 1 + Math.floor(Math.random() * 20)); mqRun(); }
function mqGrowth() {
    growthChart(document.getElementById('mqgrowth'), { sizes: [2000, 8000, 32000],
        make: n => Array.from({ length: n }, () => Math.floor(Math.random() * 1e6)),
        methods: [{ name: 'monotonic queue', run: a => windowMax(a, a.length >> 2).reduce((s, v) => s + v, 0), order: n => n },
                  { name: 'scan every window', run: a => { const k = a.length >> 2; let s = 0; for (let i = k - 1; i < a.length; i++) { let m = -Infinity; for (let j = i - k + 1; j <= i; j++) if (a[j] > m) m = a[j]; s += m; } return s; }, order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <label>window k <select id="mqk" onchange="mqRun()"><option>2</option><option>3</option><option selected>4</option><option>6</option></select></label>
  <button onClick="mqRandom()">Random array</button>
  <div id="mqplayer"></div>
  <div id="mqgrowth"></div>
</div>'''
further = [
 '<li><a href="../sliding-window/index.html">Sliding Windows with k Distinct Values</a> - two pointers over a window, the setting this structure works in.</li>',
 '<li><a href="../largest-rectangle/index.html">Largest Rectangle in a Histogram</a> - the monotonic stack, the same idea without the front end.</li>',
 '<li><a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a> - the transitions it speeds up.</li>',
]
page('monotonic-queue/index.html', 'Monotonic Queue', body, 'cores/monotonic-queue.js', demo_js, demo_html, 'mqRandom(); mqGrowth();', further)
