import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>On a plan there are twenty thousand straight cables. No two of them may touch, or there will be a short circuit. Is the plan all right?</p>
<p>You could compare each cable with every other. That makes two hundred million pairs. But most of them lie at quite different ends of the plan. They can't touch at all, and still you look at them.</p>
<p>So take a ruler, hold it upright, and <b>push it slowly across the plan from left to right</b>. At each moment you see only the cables that lie under it. And among those only the ones side by side can touch next.</p>
<p>In the same way a program checks whether a drawn shape crosses itself, or whether the roads on a map are put together properly.</p>
<p>I like it because you only have to look at neighbours, and still you miss nothing.</p>

<h3 id="five-sticks">Five Sticks</h3>
<p>Here are five sticks. A, B and C lie quite flat, D is steep, and E is at the bottom right:</p>
<img src="img/sweep.svg" alt="five sticks; A at the bottom, B at the top, C short between them, D steep and crossing B, E at the bottom right; the dashed ruler stands where D begins"/>
<p>Push the ruler from left to right. It has to stop only where a stick begins or ends. Remember the order from bottom to top. Whenever two become neighbours, look whether they touch:</p>
<table class="steps words">
<thead><tr><th>what happens</th><th>from bottom to top</th><th>new pairs</th><th>touch?</th></tr></thead>
<tbody>
<tr><td>A begins</td><td>A</td><td></td><td></td></tr>
<tr><td>B begins</td><td>A, B</td><td>A and B</td><td>no</td></tr>
<tr><td>C begins</td><td>A, C, B</td><td>A and C, C and B</td><td>no, no</td></tr>
<tr><td>C ends</td><td>A, B</td><td>A and B</td><td>no</td></tr>
<tr><td>D begins</td><td>A, B, D</td><td>B and D</td><td class="result">yes</td></tr>
</tbody>
</table>
<p>So there is a crossing, and you are done. You have looked at five pairs, and there would have been ten. E wasn't even reached. With twenty thousand sticks it is about sixty thousand looks and not two hundred million.</p>

<h3 id="why-neighbours-suffice">Why Are Neighbours Enough?</h3>
<p>Two people in a queue can't change places without standing next to each other first. It is the same with the sticks under the ruler.</p>
<p>Think of the first crossing from the left. Just before it, the two sticks lie so close together that nothing fits between them. A third one in between would have to touch one of them even earlier. So they were neighbours. And when they became neighbours, you looked at them.</p>
<p>They can become neighbours in only two ways. Either one of them has just begun, or one that lay between them has ended. At both moments you look.</p>

<h3 id="the-order">How Do You Keep the Order?</h3>
<p>When a stick begins, you have to find out where it belongs. For that you ask of a stick under the ruler, "is the new one above or below you?" With each answer half of them drop out, as with a dictionary. So the order is kept in a search tree. Then even with a thousand sticks under the ruler only ten questions are needed.</p>
<p>Whether a point lies above a stick you see from the turn. Go along the stick and then on to the point. If you turn left, it is above. That needs two multiplications and no division, so with whole numbers nothing is ever rounded.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you want to know:</p>
<ul>
<li><b>Does anything touch at all?</b> Take this. It stops at the first crossing.</li>
<li><b>Where are all the crossings?</b> Then go on. At a crossing the two sticks change places in the order, and both get a new neighbour. That is called the Bentley-Ottmann algorithm.</li>
<li><b>Only a few hundred sticks.</b> Then compare each with each. That is four lines, and hardly anything can go wrong.</li>
<li><b>All of them are short, and there are a great many.</b> Then lay a grid over the plan and compare only what lies in the same square.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Does touching count?</b> If two only share an end, as in a polygon, you usually don't want to call that a crossing. Decide it beforehand.</p>
<p><b>Upright sticks.</b> They begin and end at the same place. Say that the lower end is the beginning.</p>
<p><b>One ends where another begins.</b> At the same place let sticks begin first and end afterwards. Otherwise you miss that they touch.</p>
<p><b>No rounding.</b> If a stick lands in the wrong place in the order because of a tiny mistake, everything after that is wrong. Calculate with whole numbers.</p>
<p>Michael Shamos and Dan Hoey described it in 1976. The ruler is called a sweep line, and many other methods use it as well.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>do_any_touch(sticks) {
  stops <- all beginnings and ends, from the left
  order <- empty      # under the ruler, bottom to top
  for each stop {
    if a stick s begins {
      put s into order where it belongs
      look at s with the one below and above it
    } else {
      take s out of order
      look at the two that are neighbours now
    }
    if two that you look at touch: return them
  }
  return "none"
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Push the ruler across the five sticks step by step. On the right you see the order from top to bottom. The two that are being looked at are orange. Then take other sticks, and at last eight that don't touch. How many looks does it take there, and how many pairs would there be?</p>
'''
demo_js = ESC + r'''

const SX_CODE = ['the ruler stops where a stick begins or ends', 'a stick begins: put it into the order', '  do the two new neighbours touch?', 'a stick ends: take it out of the order', 'two touch, or the ruler is through'];
let sxPlayer = null, sxSegs = [];
function sxDraw(f) {
    const S = sxSegs, W = 500, H = 320, X = x => 10 + x * 4.8, Y = y => H - 10 - y * 3;
    const name = i => String.fromCharCode(65 + i % 26) + (i >= 26 ? Math.floor(i / 26) : '');
    let svg = '<svg viewBox="0 0 ' + (W + 120) + ' ' + H + '" width="' + (W + 120) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the sticks, the ruler and the order under it">';
    if (f.x !== undefined) svg += '<line x1="' + X(f.x) + '" y1="0" x2="' + X(f.x) + '" y2="' + H + '" stroke="blue" stroke-dasharray="5,3"/>';
    const pair = new Set(f.pair || []), inStatus = new Set(f.status || []);
    S.forEach(([p, q], i) => {
        const col = pair.has(i) ? 'darkorange' : inStatus.has(i) ? 'black' : '#999999';
        svg += '<line x1="' + X(p[0]) + '" y1="' + Y(p[1]) + '" x2="' + X(q[0]) + '" y2="' + Y(q[1]) + '" stroke="' + col + '" stroke-width="' + (pair.has(i) ? (f.hit ? 5 : 3.5) : 2) + '"/>';
        svg += '<text x="' + (X(Math.min(p[0], q[0])) - 4) + '" y="' + (Y(p[0] < q[0] ? p[1] : q[1]) + 4) + '" text-anchor="end" font-size="15" fill="' + col + '">' + name(i) + '</text>';
    });
    svg += '<text x="' + (W + 14) + '" y="16" font-size="15" fill="gray">top to bottom</text>';
    (f.status || []).slice().reverse().forEach((i, k) => svg += '<text x="' + (W + 30) + '" y="' + (38 + k * 19) + '" font-size="16" fill="' + (pair.has(i) ? 'darkorange' : 'black') + '">' + name(i) + '</text>');
    return svg + '</svg>';
}
function sxLoad(segs) {
    sxSegs = segs;
    const trace = [], r = anyIntersection(segs, null, trace), name = i => String.fromCharCode(65 + i % 26);
    const frames = [{ line: 0, status: [], note: 'There are ' + segs.length + ' sticks. The ruler has to stop at most ' + 2 * segs.length + ' times.' }];
    trace.forEach(t => frames.push(t.op === 'insert' ? { line: 1, x: t.x, status: t.status, pair: [t.seg], note: name(t.seg) + ' begins and is put into the order.' }
        : t.op === 'remove' ? { line: 3, x: t.x, status: t.status, note: name(t.seg) + ' ends and is taken out.' }
        : { line: 2, x: t.x, status: t.status, pair: t.pair, hit: t.hit, note: name(t.pair[0]) + ' and ' + name(t.pair[1]) + ' are neighbours now. ' + (t.hit ? 'They touch!' : 'They don’t touch.') }));
    frames.push({ line: 4, status: [], pair: r ? r.pair : [], hit: !!r, note: (r ? name(r.pair[0]) + ' and ' + name(r.pair[1]) + ' touch.' : 'No two of them touch.') + ' That took ' + trace.filter(t => t.op === 'test').length + ' looks. There are ' + segs.length * (segs.length - 1) / 2 + ' pairs.' });
    if (!sxPlayer) sxPlayer = new Player(document.getElementById('sxplayer'), { code: SX_CODE, frames: [], draw: sxDraw });
    sxPlayer.load(frames);
}
function sxFive() { sxLoad([[[5, 20], [80, 30]], [[10, 80], [90, 60]], [[20, 50], [45, 55]], [[55, 90], [85, 40]], [[60, 5], [95, 12]]]); }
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
  <button onClick="sxFive()">The five sticks</button>
  <button onClick="sxRandom()">Nine others</button>
  <button onClick="sxDisjoint()">Eight that don’t touch</button>
  <div id="sxplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1976.16">Geometric Intersection Problems</a> - Shamos and Hoey (1976), the sweep and its lower bound.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/TC.1979.1675432">Algorithms for Reporting and Counting Geometric Intersections</a> - Bentley and Ottmann (1979), reporting every intersection.</li>',
 '<li><a href="../rectangle-union/index.html">Area of a Union of Rectangles</a> - another sweep line, with a segment tree as its status.</li>',
]
page('segment-intersection/index.html', 'Segment Intersection by Sweep', body, 'cores/segment-intersection.js', demo_js, demo_html, 'sxFive();', further)
