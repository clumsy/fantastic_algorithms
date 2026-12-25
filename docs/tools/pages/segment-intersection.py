import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A circuit board has twenty thousand straight wires. Does any of them
touch another? There are two hundred million pairs to test, and most of
those wires are nowhere near each other.</p>
<p>The sweep-line algorithm of Shamos and Hoey decides whether any two of
$n$ line segments in the plane intersect, in $O(n \log n)$ time instead
of testing all $n(n - 1)/2$ pairs. A
vertical line sweeps from left to right, and only segments that are
next to each other along it are ever tested. Checking that a polygon
does not cross itself, or that the edges of a map meet only at their
ends, is the same question. I'm fond of it
because it is the first of the sweep-line algorithms, and the idea that
neighbours are enough carries over to many of the others.</p>

<h3 id="the-sweep">The Sweep</h3>
<p>Picture a vertical line moving from left to right. At any moment it
crosses some of the segments, and as long as no two of them intersect,
their order from bottom to top along the line stays the same. Keep that
order, the <em>status</em>, in a balanced search tree. The line only
needs to stop at the $2n$ endpoints: at a left end, insert the segment in
the status and test it against the segments just above and below it;
at a right end, remove the segment and test the two segments that have
just become neighbours:</p>
<img src="img/sweep.svg" alt="six segments A to F with a dashed vertical sweep line at x = 6, the order of the five segments it crosses, and segments A and C crossing just to its right" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="why-neighbours-suffice">Why Neighbours Suffice</h3>
<p>Two people in a queue can't swap places without first standing next to
each other. It's the same with the segments along the sweep line.</p>
<p>Take the intersection point with the smallest $x$, between two
segments $s$ and $t$. Just before it, $s$ and $t$ are adjacent in the
status: anything between them would have to cross one of them earlier.
They became adjacent at some event to the left of the point, either
when the later of them was inserted or when a segment between them was
removed, and that event tested them. So the sweep reports an
intersection no later than the event that makes the leftmost one
visible, and stops there. Each event is an insertion or deletion with
up to two tests, $O(\log n)$ with a balanced tree, for $O(n \log n)$ in
all.</p>
<p>The comparisons are exact: whether a point lies above a segment is
the sign of a cross product, so with integer coordinates there is no
rounding. Bentley and Ottmann extended the sweep in 1979 to report
<em>all</em> $k$ intersections in $O((n + k) \log n)$, by also handling
the crossing points as events where two neighbours swap. The demo's code
keeps the status in an array with binary search, which is simpler but
makes insertion $O(n)$; on $20{,}000$ stacked segments that all overlap
in $x$ it made $59{,}920$ pair tests, about $3n$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>any_intersection(segments) {
  E <- all endpoints, sorted by x (left ends before right ends at equal x)
  T <- empty status, ordered by height at the sweep line
  for each event p in E {
    s <- the segment of p
    if p is a left end {
      insert s into T
      if s meets the segment above or below it in T then return yes
    } else {
      a, b <- the segments above and below s in T
      remove s from T
      if a and b exist and meet then return yes
    }
  }
  return no
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the sweep on random segments. The sweep line is blue,
the status is listed from top to bottom, and each tested pair is shown
in orange, or red when it meets.</p>
'''
demo_js = ESC + r'''

const SX_CODE = ['sort the endpoints by x; sweep from left to right', 'left end: insert the segment into the status', '  test it against its neighbours above and below', 'right end: remove it and test the two new neighbours', 'a pair meets, or the sweep ends: no intersection'];
let sxPlayer = null, sxSegs = [];
function sxDraw(f) {
    const S = sxSegs, W = 500, H = 320, X = x => 10 + x * 4.8, Y = y => H - 10 - y * 3;
    const name = i => String.fromCharCode(65 + i % 26) + (i >= 26 ? Math.floor(i / 26) : '');
    let svg = '<svg viewBox="0 0 ' + (W + 120) + ' ' + H + '" width="' + (W + 120) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the segments, the sweep line and the status">';
    if (f.x !== undefined) svg += '<line x1="' + X(f.x) + '" y1="0" x2="' + X(f.x) + '" y2="' + H + '" stroke="blue" stroke-dasharray="5,3"/>';
    const pair = new Set(f.pair || []), inStatus = new Set(f.status || []);
    S.forEach(([p, q], i) => {
        const col = pair.has(i) ? (f.hit ? 'red' : 'darkorange') : inStatus.has(i) ? 'black' : '#999999';
        svg += '<line x1="' + X(p[0]) + '" y1="' + Y(p[1]) + '" x2="' + X(q[0]) + '" y2="' + Y(q[1]) + '" stroke="' + col + '" stroke-width="' + (pair.has(i) ? 3.5 : 2) + '"/>';
        svg += '<text x="' + (X(Math.min(p[0], q[0])) - 4) + '" y="' + (Y(p[0] < q[0] ? p[1] : q[1]) + 4) + '" text-anchor="end" font-size="15" fill="' + col + '">' + name(i) + '</text>';
    });
    svg += '<g transform="translate(' + (W + 20) + ',16)">' + /*text 14 gray start status, top down*/'' + '</g>';
    (f.status || []).slice().reverse().forEach((i, k) => svg += '<text x="' + (W + 30) + '" y="' + (38 + k * 19) + '" font-size="16" fill="' + (pair.has(i) ? (f.hit ? 'red' : 'darkorange') : 'black') + '">' + name(i) + '</text>');
    return svg + '</svg>';
}
function sxLoad(segs) {
    sxSegs = segs;
    const trace = [], r = anyIntersection(segs, null, trace), name = i => String.fromCharCode(65 + i % 26);
    const frames = [{ line: 0, status: [], note: segs.length + ' segments, ' + 2 * segs.length + ' endpoints to sweep' }];
    trace.forEach(t => frames.push(t.op === 'insert' ? { line: 1, x: t.x, status: t.status, pair: [t.seg], note: 'x = ' + t.x + ': ' + name(t.seg) + ' starts; insert it' }
        : t.op === 'remove' ? { line: 3, x: t.x, status: t.status, note: 'x = ' + t.x + ': ' + name(t.seg) + ' ends; remove it' }
        : { line: 2, x: t.x, status: t.status, pair: t.pair, hit: t.hit, note: 'test neighbours ' + name(t.pair[0]) + ' and ' + name(t.pair[1]) + ': ' + (t.hit ? 'they meet' : 'they do not meet') }));
    frames.push({ line: 4, status: [], pair: r ? r.pair : [], hit: !!r, note: r ? name(r.pair[0]) + ' and ' + name(r.pair[1]) + ' intersect, found after ' + trace.filter(t => t.op === 'test').length + ' tests' : 'no two segments meet, after ' + trace.filter(t => t.op === 'test').length + ' tests instead of ' + segs.length * (segs.length - 1) / 2 });
    if (!sxPlayer) sxPlayer = new Player(document.getElementById('sxplayer'), { code: SX_CODE, frames: [], draw: sxDraw });
    sxPlayer.load(frames);
}
function sxRandom() {
    const r = n => Math.floor(Math.random() * n);
    sxLoad(Array.from({ length: 9 }, () => { const a = [r(90), r(100)]; return [a, [a[0] + 5 + r(30), Math.max(0, Math.min(100, a[1] + r(50) - 25))]]; }));
}
function sxDisjoint() {
    const r = n => Math.floor(Math.random() * n);
    sxLoad(Array.from({ length: 8 }, (_, i) => [[r(30), 6 + 12 * i], [60 + r(40), 10 + 12 * i]]));
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <button onClick="sxRandom()">Random segments</button>
  <button onClick="sxDisjoint()">Stacked, no crossings</button>
  <div id="sxplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1976.16">Geometric Intersection Problems</a> - Shamos and Hoey (1976), the sweep and its lower bound.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/TC.1979.1675432">Algorithms for Reporting and Counting Geometric Intersections</a> - Bentley and Ottmann (1979), reporting every intersection.</li>',
 '<li><a href="../rectangle-union/index.html">Area of a Union of Rectangles</a> - another sweep line, with a segment tree as its status.</li>',
]
page('segment-intersection/index.html', 'Segment Intersection by Sweep', body, 'cores/segment-intersection.js', demo_js, demo_html, 'sxRandom();', further)
