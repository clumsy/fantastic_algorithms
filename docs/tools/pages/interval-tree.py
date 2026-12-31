import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>It is half past ten, and the fire alarm goes off. Which meetings are going on in the building? You look into the calendar and go through the list. With seven meetings that is quickly done.</p>
<p>But what if there are a hundred thousand of them, and somebody asks every second? Perhaps ten are going on. To read all hundred thousand for these ten would be a waste.</p>
<p>So let us put the meetings in order beforehand. After that every question needs only a glance at a few of them.</p>
<p>It is the same question everywhere, only with other words. Which windows are under the mouse? Which offers are valid today? Which genes lie at this point of the chromosome?</p>
<p>I like it because one end of a meeting is all you have to look at.</p>

<h3 id="centres">Seven Meetings</h3>
<p>These are the meetings of the day:</p>
<table class="steps words">
<thead><tr><th>meeting</th><th>from</th><th>to</th></tr></thead>
<tbody>
<tr><td>A</td><td>8:00</td><td>10:00</td></tr>
<tr><td>B</td><td>9:00</td><td>12:00</td></tr>
<tr><td>C</td><td>10:00</td><td>11:00</td></tr>
<tr><td>D</td><td>11:00</td><td>14:00</td></tr>
<tr><td>E</td><td>13:00</td><td>15:00</td></tr>
<tr><td>F</td><td>14:00</td><td>17:00</td></tr>
<tr><td>G</td><td>16:00</td><td>18:00</td></tr>
</tbody>
</table>
<p>Choose a time in the middle, say one o'clock. Then there are three kinds of meetings. Some are over before it, some begin only after it, and some go on at one. Put them on three piles:</p>
<ul>
<li><b>Going on at one:</b> D and E.</li>
<li><b>Over before one:</b> A, B and C.</li>
<li><b>Later than one:</b> F and G.</li>
</ul>
<p>With the left and the right pile you do the same again. For the left one we take ten o'clock, and all three go on at ten. For the right one we take five, and that fits both. Now nothing is left.</p>

<h3 id="stabbing">What Is Going On at Half Past Ten?</h3>
<p>Begin with one o'clock. Half past ten is earlier. So F and G can't have begun yet, and you put the whole pile aside without looking at it.</p>
<p>What about D and E? <b>Both are still going on at one.</b> So you know without looking that they won't be over at half past ten. The only question is whether they have begun. That is why this pile is sorted by its beginnings:</p>
<table class="steps words">
<thead><tr><th>pile</th><th>half past ten is</th><th>sorted by</th><th>look at</th><th>result</th></tr></thead>
<tbody>
<tr><td>one o'clock</td><td>earlier</td><td>beginning</td><td>D from 11:00</td><td>too late, stop</td></tr>
<tr><td>ten o'clock</td><td>later</td><td>end</td><td>B until 12:00</td><td class="result">B is going on</td></tr>
<tr><td></td><td></td><td></td><td>C until 11:00</td><td class="result">C is going on</td></tr>
<tr><td></td><td></td><td></td><td>A until 10:00</td><td>over, stop</td></tr>
</tbody>
</table>
<p>D begins too late. Then everything that comes after it on the pile also begins too late, so you needn't look at E any more.</p>
<p>Next comes the pile for ten o'clock. Half past ten is later, so here it is the other way round. All three have begun by ten. The only question is whether they are still going on. So you go through them sorted by their ends, the last one first, and stop at A.</p>
<p>The answer is B and C:</p>
<img src="img/stab.svg" alt="seven bars from 8 to 18 o'clock; dashed lines at 10, 13 and 17 mark the piles; an orange line at half past ten crosses the bars B and C, which are orange too"/>

<h3 id="why-it-is-quick">Why It Is Quick</h3>
<p>You look only at meetings that belong to the answer, and at one more on each pile, the one that makes you stop. There are only a few piles on the way. For if you always choose the time in the middle, at most half of the beginnings and ends are left on either side.</p>
<p>A hundred thousand meetings take about fifteen steps like that. Then ten more for the ten that are going on. That is all instead of a hundred thousand.</p>
<p>Each meeting lies on only one pile. You just need the pile twice, sorted once by the beginnings and once by the ends.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on whether the list changes, and what you want to know:</p>
<ul>
<li><b>Many questions, and the list stays the same.</b> Take this.</li>
<li><b>Only one question.</b> Then simply go through the list once.</li>
<li><b>Meetings are added and called off all the time.</b> Then take a search tree sorted by the beginnings, and remember in each node the latest end below it. In many books that is the interval tree.</li>
<li><b>Only how many are going on.</b> For that <a href="../counting-intervals/index.html">a counter at the door</a> is enough.</li>
<li><b>Numbers belong to the stretches, and you want sums.</b> See the <a href="../segment-tree/index.html">segment tree</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Does the end belong to it?</b> At eleven sharp, is C still going on? Here we say yes. If you don't want that, compare with "less than" in place of "at most".</p>
<p><b>Take the middle of all beginnings and ends.</b> If you take the middle of the day instead, it may happen that all meetings are in the morning. Then the piles are uneven and there are many of them.</p>
<p><b>Exactly at the time of a pile.</b> If somebody asks about one o'clock, the whole pile belongs to the answer. You don't have to go any further, because everything else is over or hasn't begun.</p>
<p><b>Two stretches that overlap.</b> "Who is in a meeting between ten and twelve?" is a different question. Ask who is there at ten, and add everybody who begins between ten and twelve.</p>
<p>Herbert Edelsbrunner described it in 1980. In books a question like ours is called a stabbing query, as if you stuck a needle through all the bars.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>sort_into_piles(meetings) {
  if there are none: return nothing
  c <- the middle one of all beginnings and ends
  here <- the meetings that go on at c
  return a pile with
    c, here by beginning, here by end (last first),
    left:  sort_into_piles(those over before c)
    right: sort_into_piles(those that begin after c)
}

going_on(pile, x) {
  while there is a pile {
    if x &lt; c
      go through it by beginning, stop at the first
          that begins after x; then pile <- left
    else if x > c
      go through it by end, stop at the first
          that is over before x; then pile <- right
    else: take all of them and stop
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Move the slider through the day. The orange bars are the meetings that are going on. The dashed lines are the piles, and those that had to be looked at are blue. Then try it with forty meetings. How many piles are never touched?</p>
'''
demo_js = ESC + r'''

let itIv = [], itT = null;
function itRandom(n) {
    itIv = Array.from({ length: n }, (_, i) => { const a = 2.5 * Math.floor(Math.random() * 37), b = Math.min(100, a + 2.5 + 2.5 * Math.floor(Math.random() * 9)); return [a, b, i]; });
    itStart();
}
function itDay() { itIv = [[8, 10], [9, 12], [10, 11], [11, 14], [13, 15], [14, 17], [16, 18]].map(([a, b], i) => [(a - 8) * 10, (b - 8) * 10, i]); itStart(); }
const itTime = v => (8 + Math.floor(v / 10)) + ':' + String(Math.round(v % 10 * 6)).padStart(2, '0');      // the axis 0 to 100 is the day from 8:00 to 18:00
function itStart() {
    itT = intervalTree(itIv);
    itDraw();
}
function itDraw() {
    const x = Number(document.getElementById('itx').value), S = 6.4, X0 = 10, ROW = itIv.length < 10 ? 22 : 9, W = X0 * 2 + 100 * S, H = 24 + itIv.length * ROW + 14;
    const visited = new Set(); let t = itT;
    while (t) { visited.add(t); t = x < t.center ? t.left : x > t.center ? t.right : null; }
    const st = { nodes: 0 }, hits = new Set(stab(itT, x, [], st).map(iv => iv[2]));
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the meetings of the day, the piles and the time you ask about">';
    const nodes = []; const walk = t => { if (t) { nodes.push(t); walk(t.left); walk(t.right); } }; walk(itT);
    nodes.forEach(t => svg += '<line x1="' + (X0 + t.center * S) + '" y1="14" x2="' + (X0 + t.center * S) + '" y2="' + (H - 10) + '" stroke="' + (visited.has(t) ? 'blue' : '#cccccc') + '" stroke-dasharray="3,3" stroke-width="' + (visited.has(t) ? 1.5 : 1) + '"/>');
    itIv.slice().sort((p, q) => p[0] - q[0]).forEach((iv, i) => { const y = 24 + i * ROW, h = hits.has(iv[2]); svg += '<line x1="' + (X0 + iv[0] * S) + '" y1="' + y + '" x2="' + (X0 + iv[1] * S) + '" y2="' + y + '" stroke="' + (h ? 'darkorange' : '#777777') + '" stroke-width="' + (h ? 6 : 3) + '"/>'; });
    svg += '<line x1="' + (X0 + x * S) + '" y1="6" x2="' + (X0 + x * S) + '" y2="' + H + '" stroke="darkorange" stroke-width="2"/>';
    document.getElementById('itout').innerHTML = svg + '</svg><p>At ' + itTime(x) + (hits.size === 1 ? ' one' : ' ' + (hits.size || 'none')) + ' of the ' + itIv.length + ' meetings ' + (hits.size === 1 ? 'is' : 'are') + ' going on. To find that out, ' + st.nodes + ' of ' + nodes.length + ' piles were looked at.</p>';
}
function itGrowth() {
    growthChart(document.getElementById('itgrowth'), { sizes: [1000, 10000, 100000],
        make: n => ({ iv: Array.from({ length: n }, (_, i) => { const a = Math.random() * n; return [a, a + Math.random() * 20, i]; }), qs: Array.from({ length: n }, () => Math.random() * n) }),
        methods: [{ name: 'with piles', run: d => { const T = intervalTree(d.iv); let c = 0; for (const x of d.qs) c += stab(T, x).length; return c; }, order: n => n * Math.log2(n) * Math.log2(n) },
                  { name: 'go through the list', run: d => { let c = 0; for (const x of d.qs) for (const [a, b] of d.iv) if (a <= x && x <= b) c++; return c; }, order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>time <input type="range" id="itx" min="0" max="100" step="2.5" value="25" style="width: 50%;" oninput="itDraw()" /></label>
  <button onClick="itDay()">The seven meetings</button>
  <button onClick="itRandom(40)">Forty others</button>
  <div id="itout"></div>
  <p>Here $n$ questions are asked about $n$ meetings. The time for the piles includes sorting them.</p>
  <div id="itgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-540-77974-2">Computational Geometry: Algorithms and Applications</a> - de Berg, Cheong, van Kreveld and Overmars (2008), chapter 10, with interval and segment trees.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Interval_tree">Interval tree</a> - Wikipedia, the centered tree and the augmented search tree.</li>',
 '<li><a href="../segment-tree/index.html">Segment Trees with Lazy Propagation</a> - another tree over the line, for range updates.</li>',
]
page('interval-tree/index.html', 'Interval Trees', body, 'cores/interval-tree.js', demo_js, demo_html, 'itDay(); itGrowth();', further)
