import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Cut the outline of your country out of cardboard, and balance it on the tip of a pencil. The point where it stays level is the centre of the country. Museums have really done that.</p>
<p>A computer doesn't need cardboard. It has a list of corners, walks round the border once, and knows the point exactly.</p>
<p>With the same short walk you can do two more things. You can cut a shape along a line, as with scissors. And you can say how much ground several shapes cover together, even if they lie on top of each other. That is what you want to know if three radio masts serve a town, or if you draw only what fits into a window.</p>
<p>I like it because all three use the same small calculation, and it is hardly longer than a line.</p>

<h3 id="the-centroid">An L Out of Cardboard</h3>
<p>Take an L with the corners $(0,0)$, $(6,0)$, $(6,2)$, $(2,2)$, $(2,6)$ and $(0,6)$. Where does it balance?</p>
<p>By hand you would cut it into two rectangles. The one that lies has the area $12$ and its middle at $(3, 1)$. The one that stands has the area $8$ and its middle at $(1, 4)$. Now take the average, but let the larger one count more:</p>
$$x = \frac{12 \cdot 3 + 8 \cdot 1}{20} = 2.2 \qquad y = \frac{12 \cdot 1 + 8 \cdot 4}{20} = 2.2$$
<p><b>The point $(2.2, 2.2)$ isn't on the cardboard at all.</b> The inner corner is at $(2, 2)$. So you can't balance this L on a pencil. You would have to glue a strip across.</p>
<p><b>And it isn't the average of the corners.</b> That would be $(2.67, 2.67)$. A border with many small bends has many corners in one place, and they would pull the average there. The cardboard doesn't care about corners. It only cares how much of it lies where.</p>

<h3 id="one-walk">One Walk Round the Border</h3>
<p>A computer can't see the two rectangles. So it takes triangles. Every side of the shape makes a triangle with the point $(0,0)$. Twice its area is $x_1 y_2 - x_2 y_1$, and its middle is a third of the sum of its corners:</p>
<table class="steps">
<thead><tr><th>side</th><th>twice the area</th><th>x&#8321; + x&#8322;</th><th>product</th></tr></thead>
<tbody>
<tr><td>(6,0) to (6,2)</td><td>12</td><td>12</td><td>144</td></tr>
<tr><td>(6,2) to (2,2)</td><td>8</td><td>8</td><td>64</td></tr>
<tr><td>(2,2) to (2,6)</td><td>8</td><td>4</td><td>32</td></tr>
<tr><td>(2,6) to (0,6)</td><td>12</td><td>2</td><td>24</td></tr>
<tr><td>together</td><td class="result">40</td><td></td><td class="result">264</td></tr>
</tbody>
</table>
<p>The other two sides go through $(0,0)$ and give nothing. The area is $40 / 2 = 20$. And $x = 264 / (3 \cdot 40) = 2.2$. For $y$ it is the same with the other numbers.</p>
<p><b>Triangles outside the shape don't matter.</b> If you walk the other way past $(0,0)$, the area is negative, and it takes away just what was too much. That is why it works for any shape, as for the <a href="../polygon-area/index.html">area</a>.</p>

<h3 id="cutting-by-a-line">Cutting With Scissors</h3>
<p>Cut the L at the height $3$ and keep the lower part. Walk round, and look at which side of the line each corner is:</p>
<table class="steps">
<thead><tr><th>corner</th><th>below 3?</th><th>write down</th></tr></thead>
<tbody>
<tr><td>(0,0), (6,0), (6,2), (2,2)</td><td>yes</td><td>all four</td></tr>
<tr><td>on the way to (2,6)</td><td>crosses</td><td class="result">(2,3)</td></tr>
<tr><td>(2,6), (0,6)</td><td>no</td><td></td></tr>
<tr><td>on the way back to (0,0)</td><td>crosses</td><td class="result">(0,3)</td></tr>
</tbody>
</table>
<p>The new shape has six corners again and the area $14$. For a slanted line it is the same. The <a href="../dot-and-cross/index.html">cross product</a> tells you the side, and also how far along the crossing is.</p>
<img src="img/cut-union.svg" alt="left: a shape with a deep notch, cut by a red line, with the upper part shaded; right: three shapes that overlap, with the parts of their borders that lie under no other shape thick and orange"/>
<p><b>To cut at a window</b>, do it four times, once for each side. What is left is what you see.</p>
<p><b>A shape with a notch can fall apart</b>, as on the left. Then you get both pieces as one shape, joined by a thin line without any width. The area is still right.</p>

<h3 id="area-of-a-union">How Much Do They Cover?</h3>
<p>Now several shapes lie on top of each other, as on the right. You can't simply add up their areas, because some ground would count twice.</p>
<p>So look only at the border of the whole. It is made of the orange pieces. Those are the parts of the sides that lie under no other shape. <b>And you already know what to do with sides.</b> Add up $x_1 y_2 - x_2 y_1$ for them and halve it.</p>
<p>You needn't put the pieces in order or join them to an outline. If three quarters of a side are free, it gives three quarters of its number. So for each side, find where it goes under another shape and where it comes out again.</p>
<p>Take two squares of $4 \times 4$, the second moved by $2$ to the right and $2$ up. You get $28$. That is right, because $16 + 16$ counts the common $2 \times 2$ twice.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Always walk the same way round.</b> Against the clock the area is positive. If one shape is listed the other way, turn it round first.</p>
<p><b>Two shapes share a side.</b> Then both have that piece in the same place. Count it for only one of them.</p>
<p><b>Far away from zero.</b> If all corners have numbers in the millions, the triangles are huge and their differences tiny, and digits get lost. Move the shape to the middle first, and move the answer back.</p>
<p><b>Earth isn't flat.</b> For a town all this is fine. For a whole country you must first choose a map, and each kind of map gives a slightly different centre.</p>
<p><b>For many shapes take a library.</b> If you need the outline of the whole and not only its area, the special cases become many. If all shapes are upright rectangles, see <a href="../rectangle-union/index.html">Area of a Union of Rectangles</a>.</p>
<p>In books the balance point is called the centroid, and to cut at a window is clipping.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>double(p, q) = p.x * q.y - q.x * p.y

balance_point(shape) {
  A <- 0
  (X, Y) <- (0, 0)
  for each side p -> q {
    a <- double(p, q)
    A <- A + a
    X <- X + a * (p.x + q.x)
    Y <- Y + a * (p.y + q.y)
  }
  return X / (3 * A), Y / (3 * A)
}

cut(shape, line) {              # keep the left side
  for each corner p with the next one q {
    a <- how far p is on the left of the line
    b <- how far q is on the left of the line
    if a >= 0: output p
    if a and b have different signs:
      output p + (q - p) * a / (a - b)
  }
}

covered(shapes) {
  for each side p -> q of each shape:
    f <- the part of it that is under no other
    total <- total + f * double(p, q)
  return total / 2
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Three shapes lie on the table. Cut the blue one with a random line, find where each of them balances, or see how much they cover together. The orange pieces are the only ones that count for that.</p>
'''
demo_js = ESC + r'''

let poP = [], poMode = 'union', poLine = null;
function poStar(cx, cy, n, s) {
    for (;;) {
        const ang = Array.from({ length: n }, (_, i) => (i + Math.random() * 0.7) * 2 * Math.PI / n);
        const P = ang.map(a => { const r = 45 + Math.random() * s; return [Math.round(cx + r * Math.cos(a)), Math.round(cy + r * Math.sin(a))]; });
        if (signedArea(P) > 0) return P;
    }
}
function poNew() { poP = [poStar(180, 175, 8, 80), poStar(300, 170, 7, 75), poStar(240, 120, 6, 60)]; poLine = null; poDraw(); }
function poDraw() {
    const H = 320, f = p => p[0].toFixed(1) + ',' + (H - p[1]).toFixed(1);
    let svg = '<svg viewBox="0 0 480 ' + H + '" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="random polygons">';
    const cols = ['#2962ff', '#e67e22', '#2e7d32'];
    poP.forEach((P, k) => svg += '<polygon points="' + P.map(f).join(' ') + '" fill="' + cols[k] + '" fill-opacity="' + (poMode === 'union' ? 0.12 : 0.18) + '" stroke="' + cols[k] + '" stroke-width="1.2" stroke-dasharray="' + (poMode === 'union' ? '4,3' : '') + '"/>');
    let note = '';
    if (poMode === 'cut') {
        if (!poLine) { const a = Math.random() * Math.PI, c = [240 + Math.random() * 60 - 30, 160 + Math.random() * 60 - 30]; poLine = [[c[0] - 300 * Math.cos(a), c[1] - 300 * Math.sin(a)], [c[0] + 300 * Math.cos(a), c[1] + 300 * Math.sin(a)]]; }
        const L = polygonCut(poP[0], poLine[0], poLine[1]);
        if (L.length) svg += '<polygon points="' + L.map(f).join(' ') + '" fill="' + cols[0] + '" fill-opacity="0.45" stroke="' + cols[0] + '" stroke-width="2.5"/>';
        svg += '<line x1="' + poLine[0][0] + '" y1="' + (H - poLine[0][1]) + '" x2="' + poLine[1][0] + '" y2="' + (H - poLine[1][1]) + '" stroke="red" stroke-width="2"/>';
        note = 'What is left of the blue shape has an area of ' + (L.length ? signedArea(L) : 0).toFixed(0) + ', out of ' + signedArea(poP[0]).toFixed(0) + '.';
    } else if (poMode === 'centroid') {
        poP.forEach((P, k) => { const c = centroid(P); svg += '<circle cx="' + c[0].toFixed(1) + '" cy="' + (H - c[1]).toFixed(1) + '" r="5" fill="' + cols[k] + '"/>'; });
        note = 'Centroids: ' + poP.map(P => centroid(P).map(v => v.toFixed(1)).join(', ')).map(s => '(' + s + ')').join(', ') + '.';
    } else {
        const inside = (P, q) => { let w = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const a = P[i], b = P[j]; if ((a[1] > q[1]) !== (b[1] > q[1]) && q[0] < a[0] + (b[0] - a[0]) * (q[1] - a[1]) / (b[1] - a[1])) w = !w; } return w; };
        poP.forEach((P, k) => P.forEach((a, i) => {
            const b = P[(i + 1) % P.length]; let run = null;
            for (let t = 0; t <= 100; t++) {
                const p = [a[0] + (b[0] - a[0]) * t / 100, a[1] + (b[1] - a[1]) * t / 100], free = !poP.some((Q, j) => j !== k && inside(Q, p));
                if (free && !run) run = p;
                if ((!free || t === 100) && run) { svg += '<line x1="' + run[0].toFixed(1) + '" y1="' + (H - run[1]).toFixed(1) + '" x2="' + p[0].toFixed(1) + '" y2="' + (H - p[1]).toFixed(1) + '" stroke="darkorange" stroke-width="3.5"/>'; run = null; }
            }
        }));
        const U = polygonUnionArea(poP), S = poP.reduce((s, P) => s + signedArea(P), 0);
        note = 'Together they cover ' + U.toFixed(0) + '. If you simply add up the three areas, you get ' + S.toFixed(0) + '.';
    }
    document.getElementById('pofig').innerHTML = svg + '</svg>';
    document.getElementById('ponote').textContent = note;
}
function poShow(m) { if (m === 'cut') poLine = null; poMode = m; poDraw(); }
'''
demo_html = r'''
<div id="demo">
  <button onClick="poNew()">New shapes</button> <button onClick="poShow('cut')">Cut</button>
  <button onClick="poShow('centroid')">Balance</button> <button onClick="poShow('union')">How much is covered?</button>
  <div id="pofig"></div>
  <p id="ponote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/360767.360802">Reentrant Polygon Clipping</a> - Sutherland and Hodgman (1974), Communications of the ACM.</li>',
 '<li><a rel="external" href="https://github.com/kth-competitive-programming/kactl/tree/main/content/geometry">KACTL geometry</a> - PolygonCut, PolygonCenter and PolygonUnion in the KTH contest notebook, which this code follows.</li>',
 '<li><a rel="external" href="https://doi.org/10.1017/CBO9780511804120">Computational Geometry in C</a> - O\'Rourke (1998), chapter 1 on areas and centroids.</li>',
]
page('polygon-operations/index.html', 'Polygon Cuts, Centroids and Unions', body, 'cores/polygon-operations.js', demo_js, demo_html, 'poNew();', further)
