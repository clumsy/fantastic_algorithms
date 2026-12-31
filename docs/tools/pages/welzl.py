import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A village is to get a radio mast. It should reach every house, and it should be <b>as weak as possible</b>, for a strong one costs more. Where do you put it?</p>
<p>In the middle, of course. But the middle of what? The average of all houses is wrong. If ninety of them stand close together and one far away, the average lies with the ninety, and for the one far away you need a huge range.</p>
<p>What you are looking for is the smallest circle in which all the houses lie. The mast stands at its centre. And only two or three houses really matter, the ones at the very edge. But which are they?</p>
<p>In computer games such a circle is laid around every figure. If two circles don't touch, the figures can't touch either, and nobody has to look more closely.</p>
<p>I like it because you only have to shuffle the houses beforehand, and a hopelessly slow method becomes a quick one.</p>

<h3 id="two-or-three-points">Five Houses</h3>
<p>Take the houses one after the other, and always keep the smallest circle for those you have so far. The distances are in metres:</p>
<table class="steps words">
<thead><tr><th>house</th><th>so</th><th>range</th></tr></thead>
<tbody>
<tr><td>1</td><td>put the mast right there</td><td>0</td></tr>
<tr><td>2</td><td>outside, so halfway between 1 and 2</td><td>300</td></tr>
<tr><td>3</td><td>150 away, that is inside, nothing changes</td><td>300</td></tr>
<tr><td>4</td><td>412 away, outside, so a new circle</td><td class="result">316</td></tr>
<tr><td>5</td><td>100 away, inside, nothing changes</td><td>316</td></tr>
</tbody>
</table>
<p>With house 4 the mast has to move. The new circle goes through 1, 2 and 4. These three stand on its edge, and all the others are inside:</p>
<img src="img/step.svg" alt="five houses; the old circle through 1 and 2 is grey and dashed and doesn’t reach house 4; the new one through 1, 2 and 4 is blue, and its centre lies a little higher"/>
<p>You could move houses 3 and 5 about a little, and nothing would change. <b>Two or three houses at the edge fix the circle.</b> Either two of them lie exactly opposite each other, or it is three.</p>

<h3 id="adding-points">How Do You Find the New Circle?</h3>
<p>If a house is inside, there is nothing to do. If it is outside, you know something important. <b>It lies on the edge of the new circle.</b> For if it were well inside, you could shrink the new circle a little towards the old one, and it wouldn't be the smallest.</p>
<p>So begin again from the front with this one house fixed on the edge. Go through all the earlier ones. If one of them is outside, it has to be on the edge too. Then go once more through those before it, with two fixed. If there is a third outside, the three fix the circle.</p>
<p>Here you can go through it step by step. Houses on the edge are blue, and the one just being asked has an orange ring. You can move them about, add one with a click and remove one with a double click:</p>
<div id="wzfig"><img src="img/circle.svg" alt="five houses in their smallest circle, which passes through three of them" style="display: block; width: 40%; margin: 2em auto;"/></div>

<h3 id="why-random-order">Shuffle First</h3>
<p>Beginning again costs time. If every new house lies further out than all before, you begin again every time. I tried it with 1,000 houses in a spiral, from the inside to the outside. I had to ask 31 million times whether a house is inside. After shuffling, the same houses needed about 5,000 questions.</p>
<p>Why does that help so much? Look at the first hundred houses. At most three of them fix the circle. Was the hundredth one of those three? In a shuffled order each of the hundred is equally likely to come last. So it happens <b>at most 3 times in 100</b>.</p>
<p>And if it does, you go through a hundred houses. On average that makes three. With the thousandth house it happens 3 times in 1,000, and you go through a thousand. That is three again. So each house costs the same on average, however many there are.</p>
<p>With 100,000 houses at random, between 5 and 16 questions for each house were enough.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>The question is what the best place should be good for:</p>
<ul>
<li><b>The one furthest away should have it as short as possible.</b> Take this.</li>
<li><b>Roughly is good enough.</b> Lay a box around all the houses and take its middle. The range is then at most 1.42 times as large, and you need only one walk through.</li>
<li><b>There are to be several masts.</b> Then look at <a href="../k-means/index.html">groups around a centre</a>.</li>
<li><b>The smallest box around something, turned as you like.</b> Then lay <a href="../rotating-calipers/index.html">two parallel lines</a> against it, and turn them round.</li>
<li><b>The outline of all the houses.</b> That is the <a href="../convex-hull/index.html">convex hull</a>, as if you stretched a rubber band around them.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Really shuffle.</b> Houses often come in a sorted list, street by street. That can be just the bad order.</p>
<p><b>Allow a tiny bit more.</b> The computer rounds. A house exactly on the edge must not count as outside, or it begins again for nothing.</p>
<p><b>Three in a line.</b> No circle goes through them. Then the two outer ones are enough.</p>
<p><b>Always begin again from the front.</b> The houses in between may be outside the new circle, although they were inside the old one.</p>
<p>Emo Welzl published it in 1991. The circle is called the smallest enclosing circle, and it works in the same way for balls in space.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>smallest_circle(houses) {
  shuffle(houses)
  c <- a point at houses[1]
  for i in 2 .. n: if houses[i] is outside c {
    c <- a point at houses[i]      # i is on the edge
    for j in 1 .. i-1: if houses[j] is outside c {
      c <- circle with i and j opposite each other
      for k in 1 .. j-1: if houses[k] is outside c
        c <- circle through i, j and k
    }
  }
  return c
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Twelve houses at random. Those on the edge are blue. Click to build another one, first inside the circle and then outside. When does it change? Then take 50,000 houses. How often do you have to ask for each one?</p>
'''
demo_js = ESC + r'''

const WZ_CODE = ['begin with a point at house 1', 'for each further house i: is it outside?', '  begin again with a point at house i', '  for each house j before i: is it outside?', '    circle with i and j opposite each other', '    for each house k before j: is it outside?', '      circle through i, j and k', 'all houses are inside'];
const wzFigP = [[60, 150], [240, 150], [150, 195], [120, 30], [180, 120]];     // 100 metres are 30 pixels
let wzPlayer = null;
function wzFigDraw(f) {
    const P = wzFigP, fixed = new Set(f.fixed);
    let svg = '<svg viewBox="0 0 300 300" width="300" style="max-width: 100%; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="houses and the circle around them">';
    if (f.c) svg += '<circle cx="' + f.c.x + '" cy="' + f.c.y + '" r="' + Math.max(f.c.r, 0.5) + '" fill="none" stroke="blue" stroke-width="1.5"/>';
    P.forEach(([x, y], i) => {
        if (i === f.test) svg += '<circle cx="' + x + '" cy="' + y + '" r="11" fill="none" stroke="darkorange" stroke-width="2.5"/>';
        svg += '<circle data-i="' + i + '" cx="' + x + '" cy="' + y + '" r="6" fill="' + (fixed.has(i) ? 'blue' : 'white') + '" stroke="black" stroke-width="1.2" style="cursor: grab;"/>';
        svg += '<text x="' + (x + 8) + '" y="' + (y - 7) + '" font-size="12" fill="gray" pointer-events="none">' + (i + 1) + '</text>';
    });
    return svg + '</svg>';
}
function wzFigInit() {
    wzPlayer = new Player(document.getElementById('wzfig'), { code: WZ_CODE, frames: [], draw: wzFigDraw });
    const refresh = () => { const fr = welzlSteps(wzFigP), at = wzPlayer.i; wzPlayer.load(fr); wzPlayer.go(at > 0 ? fr.length - 1 : 0); };
    editable(wzPlayer.view, { points: wzFigP, add: true, remove: true, onChange: refresh });
    wzPlayer.load(welzlSteps(wzFigP));
    wzPlayer.go(wzPlayer.frames().length - 1);
}

let wzPoints = [];
function wzRender(msg) {
    const st = { tests: 0 }, c = enclosingCircle(wzPoints, st), S = 400;
    let svg = '<svg id="wzsvg" viewBox="0 0 ' + S + ' ' + S + '" width="' + S + '" xmlns="http://www.w3.org/2000/svg" style="border: 1px solid #ccc; cursor: crosshair; max-width: 100%;">';
    if (c) svg += '<circle cx="' + c.x * S + '" cy="' + c.y * S + '" r="' + Math.max(c.r * S, 0.5) + '" fill="none" stroke="blue" stroke-width="1.5"/>';
    const big = wzPoints.length > 2000;
    for (const p of wzPoints) {
        const on = c && Math.abs(Math.hypot(p[0] - c.x, p[1] - c.y) - c.r) < 1e-9 * (1 + c.r);
        svg += '<circle cx="' + p[0] * S + '" cy="' + p[1] * S + '" r="' + (on ? 4 : big ? 1 : 3) + '" fill="' + (on ? 'blue' : 'black') + '"/>';
    }
    svg += '</svg>';
    document.getElementById('wzout').innerHTML = svg + '<p>' + escapeHtml(msg) + ' ' + wzPoints.length.toLocaleString() + (wzPoints.length === 1 ? ' house' : ' houses') +
        (c ? '. I asked ' + st.tests.toLocaleString() + ' times whether one is inside, that is ' + (st.tests / wzPoints.length).toFixed(1) + ' for each.' : '.') + '</p>';
    document.getElementById('wzsvg').addEventListener('click', ev => {
        const r = ev.currentTarget.getBoundingClientRect();
        wzPoints.push([(ev.clientX - r.left) / r.width, (ev.clientY - r.top) / r.height]);
        wzRender('One more.');
    });
}
function wzRandom(n) {
    wzPoints = Array.from({ length: n }, () => { const a = Math.random() * 2 * Math.PI, q = 0.42 * Math.sqrt(Math.random()); return [0.5 + q * Math.cos(a), 0.5 + q * Math.sin(a) * 0.7]; });
    wzRender('');
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../livefig.js"></script>
<div id="demo">
  <button onClick="wzRandom(12)">12 houses</button>
  <button onClick="wzRandom(50000)">50,000 houses</button>
  <button onClick="wzPoints = []; wzRender('')">None</button>
  <div id="wzout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BFb0038202">Smallest Enclosing Disks (Balls and Ellipsoids)</a> - Welzl (1991), the original paper.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Smallest-circle_problem">Smallest-circle problem</a> - Wikipedia, with Megiddo\'s deterministic linear-time algorithm.</li>',
]
page('welzl/index.html', "Welzl's Smallest Enclosing Circle", body, 'cores/welzl.js', demo_js, demo_html, 'wzRandom(12); wzFigInit();', further)
