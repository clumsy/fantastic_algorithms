import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Will the sofa fit through the door? You turn it this way and that way. There are endless positions, but you don't have to try them all. The best one always has a side of the sofa flat against the door frame. So you need only as many tries as the sofa has sides.</p>
<p>The same thought helps when you wrap a present. The smallest box around it always has one side flat against the present. A factory that cuts parts from sheet metal saves a lot of money with that, and so does anyone who packs a lorry.</p>
<p>The method turns round a shape once, like a pair of calipers that a mechanic holds. Michael Shamos described it in 1978, and Godfried Toussaint gave it its name.</p>
<p>I like it because endless positions shrink to a handful, and you can feel with your hands why.</p>

<h3 id="flush-with-an-edge">A Piece of Cheese</h3>
<p>A piece of cheese is a triangle with sides of $3$, $4$ and $5$ centimetres, and with a right angle between the $3$ and the $4$. Through which slot does it just fit? Lay it on each side in turn and measure how high it is:</p>
<table class="steps">
<thead><tr><th>lies on the side</th><th>how high</th></tr></thead>
<tbody>
<tr><td>3</td><td>4</td></tr>
<tr><td>4</td><td>3</td></tr>
<tr><td>5</td><td class="result">2.4</td></tr>
</tbody>
</table>
<p>The area is $6$. If it lies on the $5$, the height must be $2 \cdot 6 / 5 = 2.4$. So a slot of $2.4$ cm is enough.</p>
<p><b>Couldn't it be even lower if you tilt it?</b> No. Try it with a real one. If it stands on a corner, you can tip it over to one side or to the other. One of the two makes it lower. You can go on until a side lies flat, and then it is stable. So the lowest position is always one with a side on the table.</p>

<h3 id="six-corners">A Shape With Six Corners</h3>
<p>Here is a larger one. For each side you need the corner that is farthest from it, and how long the shape is along that side:</p>
<table class="steps">
<thead><tr><th>side</th><th>height</th><th>length</th><th>box</th></tr></thead>
<tbody>
<tr><td>(0,7) to (3,3)</td><td>8.80</td><td>9.80</td><td>86.2</td></tr>
<tr><td>(3,3) to (8,2)</td><td class="result">6.67</td><td>10.79</td><td>71.9</td></tr>
<tr><td>(8,2) to (11,7)</td><td>9.60</td><td>7.55</td><td>72.5</td></tr>
<tr><td>(11,7) to (7,9)</td><td>7.16</td><td>9.84</td><td class="result">70.4</td></tr>
<tr><td>(7,9) to (1,9)</td><td>7.00</td><td>11.00</td><td>77.0</td></tr>
<tr><td>(1,9) to (0,7)</td><td>9.84</td><td>7.16</td><td class="result">70.4</td></tr>
</tbody>
</table>
<img src="img/calipers.svg" alt="the shape with six corners twice; on the left between two parallel lines that lie flat on one side, 6.67 apart; on the right in its smallest box, which lies flat on another side, with the area 70.4"/>
<p>It fits through a slot of $6.67$, and its smallest box has the area $70.4$. <b>These are two different sides.</b> So you must look at both columns.</p>
<p>The usual upright box is the one with the side from $(7,9)$ to $(1,9)$. It has $77$, almost a tenth more than it needs.</p>

<h3 id="the-pointers">Go Round Only Once</h3>
<p>For six corners you can look at every corner for every side. For a million corners that would be a million times a million.</p>
<p><b>But the far corner never goes back.</b> Think of a clock hand. When you go from one side to the next, the shape turns a little, always in the same direction. So the corner that is farthest away can only move on in this direction, too.</p>
<p>So keep a finger on it. For the next side, move the finger on as long as the next corner is farther away. When you have been round all sides, your finger has also been round once. That makes about two million steps, and not a million million.</p>
<p>For the box you need two more fingers, for the ends on the left and on the right. They never go back either.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>It answers questions about slots and boxes:</p>
<ul>
<li><b>Does it fit through?</b> For a sofa, a pipe or a parcel on a belt.</li>
<li><b>The smallest box.</b> For packing, for cutting, or for a picture that was scanned crookedly. The box around the text tells you how far to turn it.</li>
<li><b>The two corners that are farthest apart.</b> With two fingers on opposite sides you find them, too. It is in <a href="../convex-hull/index.html">Convex Hull</a>.</li>
<li><b>A first test for collisions.</b> If the slanted boxes of two things don't touch, the things don't either.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>First wrap it.</b> A star or a cloud of points has dents. Take the <a href="../convex-hull/index.html">hull</a> around it. The box and the slot are the same for both.</p>
<p><b>A real sofa has three dimensions.</b> For a box in space it isn't true that one of its faces must lie flat. There you need something harder. And a sofa that must go round a corner in the hall is another famous riddle.</p>
<p><b>Smallest in what?</b> The least area and the least edge length can belong to different sides. Decide what you pay for.</p>
<p><b>Compare without roots.</b> The height is a <a href="../dot-and-cross/index.html">cross product</a> divided by the length of the side. While the finger moves, the side is the same, so compare only the cross products. With whole numbers that is exact.</p>
<p><b>Three corners in a line</b> confuse the finger, because the next corner is exactly as far. Take out the middle one first.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># corners c[0..h-1], against the clock, no dents
go_round(c) {
  far <- 1
  right <- 1
  for each side i, from c[i] to c[i+1] {
    e <- c[i+1] - c[i]
    move far on while the next corner is higher
      above the side:       cross(e, p - c[i])
    move right on while the next corner is
      further along e:      dot(e, p - c[i])
    if i = 0: left <- far
    move left on while the next corner is
      further back along e

    height <- cross(e, c[far] - c[i]) / |e|
    length <- dot(e, c[right] - c[left]) / |e|
    remember the smallest height,
             the smallest height * length
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Drag the points, or click to add one. The page shows the narrowest slot or the smallest box, and the side that lies flat is thick. Move a point slowly, and watch the box jump from one side to another.</p>
'''
demo_js = ESC + r'''

let rcP = [[60, 210], [120, 90], [250, 60], [330, 150], [280, 250], [150, 270], [200, 160], [90, 150]];
let rcDrag = -1, rcMode = 'area';
function rcDraw() {
    const H = convexHull(rcP), S = 380, el = document.getElementById('rcfig');
    let svg = '<svg viewBox="0 0 ' + S + ' 320" width="' + S + '" height="320" xmlns="http://www.w3.org/2000/svg" style="touch-action: none; cursor: crosshair;">';
    let note = '';
    if (H.length >= 3) {
        const R = minRectangle(H, rcMode === 'width' ? 'height' : rcMode), W = width(H);
        if (rcMode === 'width') {
            const a = H[W.edge], b = H[(W.edge + 1) % H.length], e = sub(b, a), L = Math.hypot(e[0], e[1]), u = [e[0] / L, e[1] / L], n = [-u[1], u[0]];
            for (const t of [0, W.height]) { const p = [a[0] - 400 * u[0] + t * n[0], a[1] - 400 * u[1] + t * n[1]], q = [a[0] + 400 * u[0] + t * n[0], a[1] + 400 * u[1] + t * n[1]];
                svg += '<line x1="' + p[0] + '" y1="' + p[1] + '" x2="' + q[0] + '" y2="' + q[1] + '" stroke="blue" stroke-dasharray="5,3"/>'; }
            note = 'The narrowest slot is ' + W.height.toFixed(1) + ' wide, and the thick side lies flat.';
        } else {
            svg += '<path d="M' + R.corners.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' L') + ' Z" fill="none" stroke="red" stroke-dasharray="5,3"/>';
            note = 'The box with the least ' + (rcMode === 'area' ? 'area has ' + R.area.toFixed(0) : 'edge has ' + R.perimeter.toFixed(1)) + ', and the thick side lies flat.';
        }
        svg += '<path d="M' + H.map(p => p.join(',')).join(' L') + ' Z" fill="#eef2ff" fill-opacity="0.6" stroke="black" stroke-width="2"/>';
        const k = rcMode === 'width' ? W.edge : R.edge, ea = H[k], eb = H[(k + 1) % H.length];
        svg += '<line x1="' + ea[0] + '" y1="' + ea[1] + '" x2="' + eb[0] + '" y2="' + eb[1] + '" stroke="' + (rcMode === 'width' ? 'blue' : 'red') + '" stroke-width="4"/>';
    }
    rcP.forEach((p, i) => svg += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="6" fill="black" data-i="' + i + '"/>');
    el.innerHTML = svg + '</svg>';
    document.getElementById('rcout').textContent = rcP.length + ' points, and ' + H.length + ' of them are corners. ' + note;
    const s = el.querySelector('svg'), at = ev => { const r = s.getBoundingClientRect(); return [(ev.clientX - r.left) * S / r.width, (ev.clientY - r.top) * 320 / r.height]; };
    s.onpointerdown = ev => { const q = at(ev), i = rcP.findIndex(p => Math.hypot(p[0] - q[0], p[1] - q[1]) < 12); if (i >= 0) rcDrag = i; else { rcP.push(q.map(Math.round)); rcDraw(); } };
    s.onpointermove = ev => { if (rcDrag >= 0) { rcP[rcDrag] = at(ev).map(Math.round); rcDraw(); } };
    s.onpointerup = () => { rcDrag = -1; };
}
function rcSet(m) { rcMode = m; rcDraw(); }
function rcRandom() { rcP = Array.from({ length: 12 }, () => [30 + Math.round(Math.random() * 320), 30 + Math.round(Math.random() * 260)]); rcDraw(); }
'''
demo_html = r'''
<div id="demo">
  <p><button onClick="rcSet('width')">Narrowest slot</button>
  <button onClick="rcSet('area')">Smallest box</button>
  <button onClick="rcSet('perimeter')">Box with the shortest edge</button>
  <button onClick="rcRandom()">Random points</button></p>
  <div id="rcfig"></div>
  <p id="rcout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://www-cgrl.cs.mcgill.ca/~godfried/publications/calipers.pdf">Solving Geometric Problems with the Rotating Calipers</a> - Toussaint (1983), Proceedings of IEEE MELECON.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/360881.360919">Determining the Minimum-Area Encasing Rectangle for an Arbitrary Closed Curve</a> - Freeman and Shapira (1975), Communications of the ACM 18(7).</li>',
 '<li>Computational Geometry - Shamos (1978), PhD thesis, Yale University, the diameter by antipodal pairs.</li>',
]
page('rotating-calipers/index.html', 'Rotating Calipers: Width and Bounding Rectangles', body, 'cores/rotating-calipers.js', demo_js, demo_html, 'rcDraw();', further)
