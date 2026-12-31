import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Draw three dots as the corners of a triangle, and put your pencil anywhere. Roll a die to choose a corner, go half of the way towards it, and make a mark. Then roll again.</p>
<p>Do that a few thousand times. You would expect a grey cloud. But out comes a triangle full of triangular holes, each one exactly in its place. Chance alone draws a perfect pattern.</p>
<p>With slightly different rules the same game draws a fern that looks as if it had just been picked. Films and computer games make plants like this, and in the nineties whole encyclopaedias stored their photos in this way.</p>
<p>John Hutchinson found the theory in 1981, and Michael Barnsley made the game and the fern famous.</p>
<p>I like it because everything in it is random, and the result never is.</p>

<h3 id="five-jumps">Five Jumps</h3>
<p>Let the corners be $A = (0, 0)$, $B = (8, 0)$ and $C = (0, 8)$. Begin at $(8, 8)$, far outside. The die says $A$, $B$, $C$, $A$, $B$:</p>
<table class="steps">
<thead><tr><th>corner</th><th>you land at</th></tr></thead>
<tbody>
<tr><td></td><td>8, 8</td></tr>
<tr><td>A</td><td>4, 4</td></tr>
<tr><td>B</td><td>6, 2</td></tr>
<tr><td>C</td><td>3, 5</td></tr>
<tr><td>A</td><td>1.5, 2.5</td></tr>
<tr><td>B</td><td class="result">4.75, 1.25</td></tr>
</tbody>
</table>
<p>To go halfway you take the average, first of the left numbers and then of the right ones.</p>
<img src="img/triangle.svg" alt="the triangle with corners A, B and C made of many small triangles in three colours, red near A, blue near B and green near C, with a white hole in the middle; a black line shows the first five jumps from outside into it"/>
<p>The colours show which corner came last. Everything near $A$ is red.</p>

<h3 id="why-there-are-holes">Why There Are Holes</h3>
<p>Say you are anywhere in the triangle, and the die says $A$. You go halfway, so you land in the half that is closer to $A$. That is a small copy of the whole triangle, half as wide.</p>
<p>For $B$ it is the same, and for $C$. So you always land in one of three small copies. <b>What is between them can never be hit.</b> That is the big hole in the middle.</p>
<p>Now look at one of the copies. It is the whole picture at half the size, so it has a hole in its middle too. And its three parts have holes as well. It goes on like this for ever.</p>

<h3 id="why-the-start-doesnt-matter">Why the Start Doesn't Matter</h3>
<p>Two people start in different places and use the same rolls of the die. They both go halfway to the same corner. So the distance between them is halved.</p>
<p>After ten jumps it is a thousand times smaller. After twenty it is a million times smaller, and you can't see it any more. So wherever you begin, you soon land on the picture, and then you never leave it.</p>
<p>That is why programs throw away the first $20$ points or so.</p>

<h3 id="the-attractor">A Fern From 24 Numbers</h3>
<p>To go halfway to a corner is a very simple rule. It takes the whole picture and makes it half as large. You can also turn it a little, squeeze it or lean it over. Six numbers are enough to say how.</p>
<p>Barnsley's fern has four rules. Each one makes a small copy of the whole fern:</p>
<img src="img/fern.svg" alt="left: a fern in four colours, the stem brown, the large upper part green, and the lowest leaf on each side blue and red; right: a grey box round the whole fern and the four smaller boxes that the four rules make of it"/>
<p>The colours show which rule made which part:</p>
<ul>
<li><b>Green, $85\%$ of the time.</b> Go up a bit and turn a little. This makes the whole fern without the two lowest leaves.</li>
<li><b>Blue and red, $7\%$ each.</b> These make the lowest leaf on the left and on the right.</li>
<li><b>Brown, $1\%$.</b> Squeeze everything into a line. That is the stem.</li>
</ul>
<p>Look at one leaf. It is a small fern with leaves of its own. Nobody drew that. It follows from the four rules.</p>
<p><b>Why not all four equally often?</b> The stem is only a thin line. If it got every fourth point, the leaves would stay thin. So give each rule about as many points as its part is large.</p>

<h3 id="how-to-find-the-rules">How to Find the Rules for a Picture</h3>
<p>Take the picture you want, and cover it with small copies of itself. For each copy write down how it was made smaller, turned and moved. That is all. If the copies cover the picture well, the game draws something very close to it.</p>
<p>So a picture becomes a short list of numbers. That is how the photos in the encyclopaedias were stored. It took a long time to find the numbers, and JPEG was good enough, so hardly anybody does it any more.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Every rule must make things smaller.</b> If one makes them larger, the points run away.</p>
<p><b>Don't take a bad random generator.</b> The pattern shows any fault in it. If two corners never follow each other, large parts stay white.</p>
<p><b>You can do it without chance.</b> Apply all rules to every point, again and again. With three rules you have $3^8 = 6{,}561$ points after eight rounds. The game needs memory for only one point.</p>
<p>In books the rules together are called an iterated function system, and the picture is its attractor. It is the only picture that is exactly covered by its own small copies.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>play(rules, n) {
  p <- any point
  repeat 20 times:            # get onto the picture
    p <- a random rule, applied to p
  repeat n times {
    r <- a random rule, by its chance
    p <- r applied to p
    draw p in the colour of r
  }
}

# a rule has six numbers
apply((a, b, c, d, e, f), (x, y)):
  (a * x + b * y + e,  c * x + d * y + f)

# halfway to the corner (u, v)
(1/2, 0, 0, 1/2, u/2, v/2)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Play the game yourself. Begin with $2{,}000$ points and take more, and watch the picture get clear. The colour shows which rule made a point. Then let all rules come equally often and see what happens to the fern.</p>
'''
demo_js = ESC + r'''

function cgRun() {
    const kind = document.getElementById('cgk').value, n = +document.getElementById('cgn').value, mode = document.getElementById('cgp').value;
    let maps = IFS[kind];
    if (mode === 'area') maps = evenProbabilities(maps);
    else if (mode === 'equal') maps = maps.map(m => [...m.slice(0, 6), 1]);
    const t0 = performance.now(), { xs, ys, which } = chaosGame(maps, n), ms = performance.now() - t0;
    let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
    for (let i = 0; i < n; i++) { if (xs[i] < x0) x0 = xs[i]; if (xs[i] > x1) x1 = xs[i]; if (ys[i] < y0) y0 = ys[i]; if (ys[i] > y1) y1 = ys[i]; }
    const W = 360, cv = document.getElementById('cgcv'), ctx = cv.getContext('2d'), sc = (W - 10) / Math.max(x1 - x0, y1 - y0), img = ctx.createImageData(W, W);
    const COLS = [[160, 82, 45], [42, 138, 42], [37, 99, 235], [220, 38, 38]];
    for (let i = 0; i < n; i++) {
        const px = Math.floor(5 + (xs[i] - x0) * sc + (W - 10 - (x1 - x0) * sc) / 2), py = Math.floor(W - 5 - (ys[i] - y0) * sc - (W - 10 - (y1 - y0) * sc) / 2);
        if (px < 0 || py < 0 || px >= W || py >= W) continue;
        const c = COLS[which[i] % 4], o = 4 * (py * W + px);
        img.data[o] = c[0]; img.data[o + 1] = c[1]; img.data[o + 2] = c[2]; img.data[o + 3] = Math.min(255, img.data[o + 3] + 110);
    }
    ctx.putImageData(img, 0, 0);
    document.getElementById('cgnote').textContent = n.toLocaleString('en-US') + ' points in ' + ms.toFixed(0) + ' ms. The chances of the rules are ' + maps.map(m => (m[6] / maps.reduce((s, q) => s + q[6], 0)).toFixed(2)).join(', ') + '. They make things at most this large: ' + maps.map(m => contraction(m).toFixed(2)).join(', ') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>picture <select id="cgk" onchange="cgRun()"><option value="sierpinski">triangle</option><option value="fern">fern</option><option value="dragon">dragon</option><option value="maple">maple leaf</option></select></label>
  <label>points <select id="cgn" onchange="cgRun()"><option>2000</option><option>20000</option><option selected>200000</option><option>1000000</option></select></label>
  <label>chances <select id="cgp" onchange="cgRun()"><option value="given" selected>usual</option><option value="area">by size</option><option value="equal">all equal</option></select></label>
  <div><canvas id="cgcv" width="360" height="360" style="width: 360px; height: 360px; max-width: 100%; border: 1px solid gray;"></canvas></div>
  <p id="cgnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1512/iumj.1981.30.30055">Fractals and Self Similarity</a> - Hutchinson (1981), existence and uniqueness of the attractor.</li>',
 '<li><a rel="external" href="https://doi.org/10.1098/rspa.1985.0057">Iterated Function Systems and the Global Construction of Fractals</a> - Barnsley and Demko (1985).</li>',
 '<li>Fractals Everywhere - Barnsley (1988), with the fern and the collage theorem.</li>',
]
page('chaos-game/index.html', 'Iterated Function Systems and the Chaos Game', body, 'cores/chaos-game.js', demo_js, demo_html, 'cgRun();', further)
