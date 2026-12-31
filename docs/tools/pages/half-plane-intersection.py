import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A museum has a room with a corner in it, like the letter L. A guard is to stand somewhere so that he sees every wall. Where can he stand? And is there such a place at all if the room is even more crooked?</p>
<p>Each wall makes one demand. "Stand on my inner side." If you know all the places that meet every demand, you have the answer. It may be a large area, a tiny one or none at all.</p>
<p>There are many questions like that. How many chairs and tables can a workshop build if wood, glue and time are short? Which area belongs to which hospital? How can a robot arm move without bumping into anything? Each time there are many simple rules, and you look for what they all allow.</p>
<p>I like it because every rule by itself is boring. Only together do they draw a shape.</p>

<h3 id="six-walls">Six Walls</h3>
<p>The room is six metres wide and six long, and one quarter of it is missing. These are the demands of its walls. By $x$ we mean how far you stand from the left, by $y$ how far from the bottom:</p>
<table class="steps words">
<thead><tr><th>wall</th><th>stand</th><th>that means</th></tr></thead>
<tbody>
<tr><td>bottom</td><td>above it</td><td>y at least 0</td></tr>
<tr><td>right</td><td>to its left</td><td>x at most 6</td></tr>
<tr><td>upper edge of the short part</td><td>below it</td><td class="result">y at most 3</td></tr>
<tr><td>inner wall going up</td><td>to its left</td><td class="result">x at most 3</td></tr>
<tr><td>top</td><td>below it</td><td>y at most 6</td></tr>
<tr><td>left</td><td>to its right</td><td>x at least 0</td></tr>
</tbody>
</table>
<p>Two of the demands do nothing. Whoever keeps to "at most $3$" needn't care about "at most $6$". Four are left, and they give a square of three by three metres, in the corner of the L. There the guard sees everything:</p>
<img src="img/regions.svg" alt="left the room shaped like an L with a light blue square in its corner; right a room shaped like a U with two arms, in which no place is marked"/>
<p>The room on the right is shaped like a U. The left arm says "at most $2$ from the left", the right arm says "at least $4$". Nobody can do both. So one guard isn't enough here.</p>

<h3 id="sorting-by-angle">Slanting Walls</h3>
<p>With straight walls you can do it in your head. With slanting ones it takes a little more. Think of cutting a piece of cardboard. Each rule is a straight cut with the scissors, and one side falls away. What is left never has a dent.</p>
<p>If you cut in any order, you have to look each time which corners are cut off. That takes long with many rules. It is better to <b>sort the cuts by their direction</b> and go round once, like the hand of a clock. Then each new cut can only touch the piece at its two ends. The middle is safe.</p>
<p>For each new cut look at the last corner. If it falls away, the cut before is of no use any more, and you throw it out. Look again, until a corner stays. Then do the same at the other end, because after one full round the last cut meets the first.</p>
<p>An example. So far there are "$y$ at least $0$" and "$x$ at most $4$". Their corner is at $(4, 0)$. Now comes "$x + y$ at most $3$". For the corner that is $4 + 0$, too much, so it falls away. With it goes "$x$ at most $4$". You won't miss it. If $x + y$ is at most $3$, $x$ can't be larger than $3$ anyway.</p>

<h3 id="how-fast">How Long Does It Take?</h3>
<p>Every cut comes in once and is thrown out once at most. So going round is quick, and sorting takes longest. For a thousand rules that is about ten thousand steps. If you compared every rule with every other, it would be a million.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you want to know about the area:</p>
<ul>
<li><b>The whole area with all its corners.</b> Take this.</li>
<li><b>Only the best place in it,</b> for example the one with the largest profit. Then you needn't know the whole area. See <a href="../simplex/index.html">from corner to corner</a>.</li>
<li><b>More than two or three numbers to choose.</b> Then you can't draw it any more. See <a href="../simplex/index.html">the same post</a>.</li>
<li><b>One shape is to be cut out of another, and they may have dents.</b> See <a href="../polygon-operations/index.html">scissors for all shapes</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Which side is the right one?</b> The easiest is to give every line a direction and say, "the good side is on the left". Then go round the room against the clock, and it is right for every wall.</p>
<p><b>The area may be open.</b> With only two or three rules it can go on for ever. So put a very large frame around everything first. If it is still there at the end, the area was open.</p>
<p><b>Two lines in the same direction.</b> Only the stricter one counts. Throw the other out at once, because parallel lines have no corner.</p>
<p><b>Nothing is left.</b> You notice it when fewer than three cuts remain, or when two of them face away from each other.</p>
<p>Michael Shamos and Dan Hoey described the question in 1976. The place from which you see every wall is called the kernel of the shape in books.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>common_area(lines) {    # the good side is on the left
  put four lines of a very large frame to them
  sort the lines by their direction
  left_over <- empty row
  for each line h {
    if h runs the same way as the last one
      keep only the stricter of the two
    while the corner of the last two is outside h
      take the last one away
    while the corner of the first two is outside h
      take the first one away
    put h at the end
  }
  tidy up where the last ones meet the first ones
  return the corners of neighbouring lines,
         or nothing if fewer than 3 are left
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Move the corners of the room, or click to add one. The blue area shows where a guard sees every wall. Begin with the room that looks like an L and pull the inner corner outwards. When does the area disappear? Go round the corners against the clock.</p>
'''
demo_js = ESC + r'''

let hpP = [];
function hpDraw() {
    const toMath = ([x, y]) => [x, -y];           // screen y points down: flip so the order is counter-clockwise in maths coordinates
    const K = kernel(hpP.map(toMath)).map(toMath);
    let svg = '<svg viewBox="0 0 480 320" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a room from above, with the places from which a guard sees every wall; drag the corners">';
    svg += '<polygon points="' + hpP.map(p => p.join(',')).join(' ') + '" fill="none" stroke="black" stroke-width="1.5"/>';
    if (K.length) svg += '<polygon points="' + K.map(p => p.map(v => v.toFixed(1)).join(',')).join(' ') + '" fill="#dde6ff" stroke="blue" stroke-width="2"/>';
    hpP.forEach(([x, y], i) => svg += '<circle data-i="' + i + '" cx="' + x + '" cy="' + y + '" r="6" fill="white" stroke="black" stroke-width="1.5" style="cursor: grab;"/>');
    document.getElementById('hpfig').innerHTML = svg + '</svg>';
    const area = polygonArea(hpP), kArea = K.length ? polygonArea(K) : 0;
    document.getElementById('hpnote').textContent = 'The room has ' + hpP.length + ' walls. ' + (K.length ? 'From ' + (100 * kArea / area).toFixed(0) + ' percent of its floor a guard sees them all.' : 'There is no place from which one guard sees them all.');
}
function hpStar(k, r1, r2) { hpP.length = 0; for (let i = 0; i < 2 * k; i++) { const r = i % 2 ? r2 : r1, a = -Math.PI / 2 - Math.PI * i / k; hpP.push([240 + r * Math.cos(a), 160 + r * Math.sin(a)]); } hpDraw(); }
function hpRoom() { hpP.length = 0; hpP.push([110, 290], [370, 290], [370, 160], [240, 160], [240, 30], [110, 30]); hpDraw(); }
function hpInit() {
    hpRoom();
    editable(document.getElementById('hpfig'), { points: hpP, add: true, remove: true, onChange: hpDraw });
}
'''
demo_html = r'''
<script src="../livefig.js"></script>
<div id="demo">
  <button onClick="hpRoom()">Like an L</button>
  <button onClick="hpStar(5, 140, 70)">Fat star</button>
  <button onClick="hpStar(5, 140, 35)">Thin star</button>
  <div id="hpfig"></div>
  <p id="hpnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1976.16">Geometric Intersection Problems</a> - Shamos and Hoey (1976).</li>',
 '<li><a href="../simplex/index.html">Simplex Method</a> - linear programs in any dimension, of which this is the two-variable feasible region.</li>',
]
page('half-plane-intersection/index.html', 'Half-Plane Intersection', body, 'cores/half-plane-intersection.js', demo_js, demo_html, 'hpInit();', further)
