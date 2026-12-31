import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A town is laid out like a chessboard, with one house on each square. The houses are to get numbers, one after the other. Whoever lives close together should have numbers that are close too.</p>
<p>The simplest way is row by row, as you read a page. Then number $5$ is next to number $6$. But the house across the street belongs to the next row, and in a large town its number is a thousand higher.</p>
<p>Can you do it so that both neighbours get close numbers, the one beside you and the one across? Not for everybody, that is impossible. But for most of them. Finish one quarter of the town before you go into the next. And do the same within each quarter.</p>
<p>Computers need that because a disk has only one direction. Maps and photos have two. If neighbours on the map also lie side by side on the disk, everything is loaded more quickly.</p>
<p>I like it because a drawing that was only meant to surprise mathematicians turned out to be useful.</p>

<h3 id="four-copies">Sixteen Houses</h3>
<p>Here are the numbers for a town with four times four houses. Begin at the bottom left with $0$ and follow them:</p>
<table class="steps">
<tbody>
<tr><td>5</td><td>6</td><td>9</td><td>10</td></tr>
<tr><td>4</td><td>7</td><td>8</td><td>11</td></tr>
<tr><td class="result">3</td><td class="result">2</td><td>13</td><td>12</td></tr>
<tr><td class="result">0</td><td class="result">1</td><td>14</td><td>15</td></tr>
</tbody>
</table>
<p>From each number to the next it is just one step. You never have to jump. The first four are the quarter at the bottom left, the next four the one above it, then come the two on the right.</p>
<p>So it is always the same shape, like a U upside down. Up, across, down. <b>First the four quarters are visited in this order, and then each quarter inside in the same way.</b> Only the two at the bottom have to be turned, so that each ends where the next begins:</p>
<img src="img/orders.svg" alt="the way through two by two, four by four and eight by eight houses; each larger one consists of four copies of the smaller one, joined at their ends"/>
<p>For a town with eight times eight houses take four copies of the middle picture, and so on.</p>

<h3 id="from-number-to-house">Where Is Number 27?</h3>
<p>You don't have to draw the whole way. Say the town has $64$ houses. Each quarter has $16$ of them. $27$ is $16$ and $11$, so it is in quarter $1$, the one at the top left. (Computers count from $0$.)</p>
<p>In there it is number $11$. Each small quarter has four houses, so $11$ is $2$ times $4$ and $3$. That means small quarter $2$, and in it house $3$:</p>
<table class="steps words">
<thead><tr><th></th><th>houses</th><th>27 is in</th></tr></thead>
<tbody>
<tr><td>the whole town</td><td>64</td><td class="result">quarter 1</td></tr>
<tr><td>this quarter</td><td>16</td><td class="result">quarter 2</td></tr>
<tr><td>and this one</td><td>4</td><td class="result">house 3</td></tr>
</tbody>
</table>
<p>So three small questions are enough. For a town with a million houses it is ten. You must only remember how the quarter is turned. It works the other way round just as well, from the house to its number.</p>

<h3 id="locality">How Close Is Close?</h3>
<p>In a town with eight times eight houses I looked at all pairs of neighbours. How many of them have numbers that are at most three apart?</p>
<table class="steps">
<thead><tr><th>numbered</th><th>close neighbours</th></tr></thead>
<tbody>
<tr><td>row by row</td><td>50 %</td></tr>
<tr><td>in quarters</td><td class="result">74 %</td></tr>
</tbody>
</table>
<p>But there is bad luck too. Look at the $2$ and the $13$ in the small town. They are next door to each other and eleven numbers apart. Along the middle line it is always like that, and no way of numbering can avoid it.</p>
<p>What does a computer gain? Somebody looks at a small piece of the map. How many separate places on the disk have to be read for that? In a map of $256$ by $256$ I tried random pieces. With a simpler way that also uses quarters but jumps it was $40$ places on average, and here it was $21$.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what the numbers are for:</p>
<ul>
<li><b>Things on a map are to be stored in one row.</b> Take this. Sort them by their number.</li>
<li><b>It has to be very simple and very quick.</b> Then mix the digits of both directions, one from here and one from there. That gives the way with the jumps. You see it on the right in the demo.</li>
<li><b>You look for the nearest one to a place.</b> Then a <a href="../kd-tree/index.html">tree of boxes</a> is better. With numbers alone you miss the unlucky neighbours.</li>
<li><b>One picture only, from top to bottom.</b> Then go row by row. The computer likes that best.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Close numbers mean close houses. But close houses don't always have close numbers.</b> If you look for neighbours, search in several places.</p>
<p><b>The town has to be a square with $2, 4, 8, 16$ and so on houses in a row.</b> If yours isn't, take the next larger one and leave out what isn't there.</p>
<p><b>Don't forget to turn.</b> If you forget it, each quarter ends in the wrong corner, and you have to jump after all.</p>
<p><b>Which way does the map look?</b> If rows are counted from the top, the picture is upside down. That does no harm, as long as you do it the same way everywhere.</p>
<p>David Hilbert drew the way in 1891. He wanted to show that a line can fill a whole square.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>house(n, number) {        # n houses in a row
  x <- 0; y <- 0
  for size = 1, 2, 4, ... while size &lt; n {
    q <- number mod 4         # which quarter
    number <- number / 4, rounded down
    if q = 0
      swap x and y                         # turned
    if q = 3
      x, y <- size - 1 - y, size - 1 - x   # turned
    if q is 1 or 2: y <- y + size
    if q is 2 or 3: x <- x + size
  }
  return (x, y)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose how large the town is and look at a random piece of it. Each colour is a stretch of numbers without a gap. On the left is the way in quarters, on the right the one with the jumps. The fewer colours, the fewer places have to be read. Look for a piece in which the right one wins.</p>
'''
demo_js = ESC + r'''

let hcRect = null;
function hcRandom() { const k = +document.getElementById('hck').value, n = 2 ** k, w = 1 + Math.floor(Math.random() * Math.max(1, n / 3)), h = 1 + Math.floor(Math.random() * Math.max(1, n / 3)); hcRect = [Math.floor(Math.random() * (n - w + 1)), Math.floor(Math.random() * (n - h + 1)), w, h]; hcRun(); }
function hcRun() {
    const k = +document.getElementById('hck').value, n = 2 ** k, S = 230 / n;
    if (!hcRect || hcRect[0] + hcRect[2] > n || hcRect[1] + hcRect[3] > n) hcRect = [Math.floor(n / 4), Math.floor(n / 5), Math.max(1, Math.floor(n / 3)), Math.max(1, Math.floor(n / 4))];
    const [x0, y0, w, h] = hcRect, colours = ['blue', 'red', 'darkgreen', 'darkorange', 'purple', 'teal', 'brown', 'magenta'];
    const panel = (ox, key, title) => {
        const pts = [], ks = [];
        for (let d = 0; d < n * n; d++) pts.push(key === 'h' ? hilbertD2XY(n, d) : mortonD2XY(d));
        let svg = '';
        for (let x = x0; x < x0 + w; x++) for (let y = y0; y < y0 + h; y++) ks.push([key === 'h' ? hilbertXY2D(n, x, y) : mortonXY2D(x, y), x, y]);
        ks.sort((a, b) => a[0] - b[0]);
        let run = 0;
        ks.forEach(([d, x, y], i) => { if (i && d !== ks[i - 1][0] + 1) run++; svg += '<rect x="' + (ox + x * S) + '" y="' + (10 + (n - 1 - y) * S) + '" width="' + S + '" height="' + S + '" fill="' + colours[run % colours.length] + '" fill-opacity="0.35"/>'; });
        if (k <= 7) svg += '<path d="' + pts.map(([x, y], i) => (i ? 'L' : 'M') + (ox + (x + 0.5) * S).toFixed(1) + ',' + (10 + (n - 0.5 - y) * S).toFixed(1)).join(' ') + '" fill="none" stroke="currentColor" stroke-width="' + (k <= 4 ? 1.5 : 0.8) + '" stroke-opacity="0.7"/>';
        svg += '<rect x="' + ox + '" y="10" width="' + n * S + '" height="' + n * S + '" fill="none" stroke="gray"/><text x="' + (ox + 115) + '" y="262" text-anchor="middle" font-size="12" fill="gray">' + title + ': ' + (run + 1) + (run ? ' places' : ' place') + '</text>';
        return { svg, runs: run + 1 };
    };
    const a = panel(5, 'h', 'without jumps'), b = panel(250, 'm', 'with jumps');
    document.getElementById('hcfig').innerHTML = '<svg viewBox="0 0 490 270" width="490" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">' + a.svg + b.svg + '</svg>';
    document.getElementById('hcnote').textContent = 'A piece with ' + w + ' × ' + h + ' houses in a town of ' + n + ' × ' + n + '. Without jumps the numbers lie in ' + a.runs + (a.runs === 1 ? ' place' : ' places') + ', with jumps in ' + b.runs + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>houses in a row <select id="hck" onchange="hcRect = null; hcRun()"><option value="2">4</option><option value="3">8</option><option value="4" selected>16</option><option value="5">32</option><option value="6">64</option><option value="7">128</option></select></label>
  <button onClick="hcRandom()">Another piece</button>
  <div id="hcfig"></div>
  <p id="hcnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01199431">Ueber die stetige Abbildung einer Line auf ein Flächenstück</a> - Hilbert (1891).</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/69.908985">Analysis of the Clustering Properties of the Hilbert Space-Filling Curve</a> - Moon, Jagadish, Faloutsos and Saltz (2001).</li>',
 '<li><a rel="external" href="https://doi.org/10.1063/1.1751381">Programming the Hilbert Curve</a> - Skilling (2004), in any number of dimensions.</li>',
]
page('hilbert-curve/index.html', 'Hilbert Curve', body, 'cores/hilbert-curve.js', demo_js, demo_html, 'hcRun();', further)
