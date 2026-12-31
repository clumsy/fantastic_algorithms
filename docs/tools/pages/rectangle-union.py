import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Posters are stuck on a wall, and some of them partly cover others. How much of the wall can't be seen any more? If you add up the posters, you get too much, because where two of them overlap, the wall is counted twice.</p>
<p>With two posters you can take away the part that they share. With three it already gets awkward, and with a hundred it is hopeless.</p>
<p>There is a simple way that always works. <b>Cut the wall into upright strips</b>, always where a poster begins or ends. In such a strip nothing changes from left to right. So you only have to know how much of its height is covered.</p>
<p>Architects need that for shadows and roofs, and makers of chips for millions of tiny rectangles. A map uses it to work out how much ground some buildings take up.</p>
<p>I like it because an area becomes a length, and lengths are so much easier.</p>

<h3 id="the-sweep">Three Posters</h3>
<p>The first one is 4 wide and 3 high and stands at the bottom left. The second is of the same size, but begins at 2, and 2 above the ground. The third is 3 by 3 and goes from 5 to 8. Added up that makes $12 + 12 + 9 = 33$.</p>
<p>Now go from left to right with an upright stick. Whenever a poster begins or ends, stop:</p>
<table class="steps">
<thead><tr><th>from</th><th>to</th><th>posters at the stick</th><th>covered height</th><th>area</th></tr></thead>
<tbody>
<tr><td>0</td><td>2</td><td>first</td><td>3</td><td>2 · 3 = 6</td></tr>
<tr><td>2</td><td>4</td><td>first and second</td><td class="result">5</td><td>2 · 5 = 10</td></tr>
<tr><td>4</td><td>5</td><td>second</td><td>3</td><td>1 · 3 = 3</td></tr>
<tr><td>5</td><td>6</td><td>second and third</td><td>4</td><td>1 · 4 = 4</td></tr>
<tr><td>6</td><td>8</td><td>third</td><td>3</td><td>2 · 3 = 6</td></tr>
</tbody>
</table>
<p>Together that is 29. So 4 of the 33 were counted twice.</p>
<img src="img/sweep.svg" alt="three posters that overlap; dashed lines cut the wall into five strips; in the second strip an orange bar shows the covered height, from 0 to 5"/>
<p>Look at the second strip. The first poster covers the heights 0 to 3 there, and the second 2 to 5. Together that isn't 6 but 5, because the piece from 2 to 3 is covered twice.</p>

<h3 id="the-covered-length">How Much of the Stick Is Covered?</h3>
<p>You could work that out anew for each strip. With a hundred posters that is fine. With a hundred thousand there are two hundred thousand strips, and it takes too long. But from one strip to the next only a single poster comes or goes.</p>
<p>So put marks on the stick, at all heights where a poster begins or ends. Two marks always have a small piece between them. Now build a tournament above it. Two pieces belong together, then two pairs, and so on up to the whole stick.</p>
<p>Each of these places remembers two things. <b>How many posters cover it completely?</b> And how much of it is covered in all? If a poster comes, add one at the few places that together make up just its height. If it goes, take one away there again.</p>
<p>And how much is covered at a place? If at least one poster covers it completely, all of it. Otherwise as much as its two halves together. At the very top stands the answer for the whole stick. In this way a poster costs about twenty small steps, and not a hundred thousand.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how many there are, and what shape they have:</p>
<ul>
<li><b>Many rectangles with straight edges.</b> Take this.</li>
<li><b>Up to some hundred.</b> Then work out the covered height anew for each strip. For that it is enough to <a href="../union-of-intervals/index.html">join stretches</a>, and you need no tournament.</li>
<li><b>Squared paper with small whole numbers.</b> Then colour the squares and count them.</li>
<li><b>About right will do.</b> Throw a thousand darts at the wall and count how many hit a poster. That works for any shape. See <a href="../monte-carlo/index.html">estimating with chance</a>.</li>
<li><b>Slanting or bent shapes.</b> Then you have to <a href="../polygon-operations/index.html">cut the shapes</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't add up the heights of the posters.</b> At the stick, too, some parts are covered twice.</p>
<p><b>Take a poster away exactly where you put it.</b> At the same places in the tournament, and one less each time. Then nothing is left over.</p>
<p><b>The last strip.</b> When the last poster ends, you are done. There must be no covered height left then. That is a good test.</p>
<p><b>Several edges at the same place.</b> Then some strips have the width 0. That does no harm, because their area is 0 too.</p>
<p>Victor Klee asked in 1977 how quickly this can be done. The way with the tournament is by Jon Bentley, from the same year.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>covered_area(posters) {
  edges <- the left and right edge of each poster,
           sorted from left to right
  stick <- tournament over all heights that occur
  area <- 0
  x <- the first edge
  for each edge e {
    area <- area + (e - x) * covered length of stick
    x <- e
    if e is a left edge: stick.add(its poster, +1)
    else: stick.add(its poster, -1)
  }
  return area
}

covered(place) {
  if a poster covers it completely: its length
  else: covered(lower half) + covered(upper half)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the three posters. Then stick twelve others on the wall. Next to the area it says what you would get by simply adding up, and what twenty thousand darts say. How long does it take with a hundred thousand posters?</p>
'''
demo_js = ESC + r'''

function ruThree() { ruRun([[0, 0, 4, 3], [2, 2, 6, 5], [5, 1, 8, 4]]); }
function ruRun(given) {
    const n = given ? 3 : Math.max(1, Math.min(200000, parseInt(document.getElementById('run').value, 10) || 12));
    const side = n > 100 ? 0.4 / Math.sqrt(n) * 2 : 0.35;
    const rects = given ? given.map(([a, b, c, d]) => [a / 9 + 0.05, 0.75 - d / 9, c / 9 + 0.05, 0.75 - b / 9]) : Array.from({ length: n }, () => { const w = side * (0.3 + Math.random()), h = side * (0.3 + Math.random()), x = Math.random() * (1 - w), y = Math.random() * (1 - h); return [x, y, x + w, y + h]; });
    const t = performance.now(), area = unionArea(rects), ms = performance.now() - t;
    const sum = rects.reduce((s, [a, b, c, d]) => s + (c - a) * (d - b), 0), say = v => given ? (81 * v).toFixed(0) : (100 * v).toFixed(1) + '% of the wall';
    let hit = 0; const K = 20000;
    for (let k = 0; k < K; k++) { const x = Math.random(), y = Math.random(); if (rects.some(([a, b, c, d]) => a <= x && x < c && b <= y && y < d)) hit++; }
    let svg = '';
    if (n <= 400) { const S = 380; svg = '<svg viewBox="0 0 ' + S + ' ' + S + '" width="' + S + '" style="max-width: 100%; border: 1px solid #ccc;" xmlns="http://www.w3.org/2000/svg" aria-label="the posters on the wall">' + rects.map(([a, b, c, d]) => '<rect x="' + a * S + '" y="' + b * S + '" width="' + (c - a) * S + '" height="' + (d - b) * S + '" fill="rgba(80,110,255,0.25)" stroke="#3050c0"/>').join('') + '</svg>'; }
    document.getElementById('ruout').innerHTML = svg + '<p>' + n.toLocaleString() + (n === 1 ? ' poster covers <b>' : ' posters cover <b>') + say(area) + '</b>. That took ' + ms.toFixed(1) + ' ms. If you simply add them up, it is ' + say(sum) + '. ' + K.toLocaleString() + ' darts say ' + (given ? (81 * hit / K).toFixed(1) : (100 * hit / K).toFixed(1) + '%') + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>posters <input type="number" id="run" value="12" min="1" max="200000" style="width: 7em;" /></label>
  <button onClick="ruRun()">Stick them on</button>
  <button onClick="ruThree()">The three from above</button>
  <div id="ruout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Klee%27s_measure_problem">Klee\'s measure problem</a> - Wikipedia, on the same question in any dimension.</li>',
 '<li><a href="../fenwick-tree/index.html">Fenwick Trees</a> - a simpler tree over prefix sums.</li>',
]
page('rectangle-union/index.html', 'Area of a Union of Rectangles', body, 'cores/rectangle-union.js', demo_js, demo_html, 'ruThree();', further)
