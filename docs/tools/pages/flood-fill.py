import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You click into the sky with the paint bucket, and the whole sky turns pink, right up to the edge of the roofs. How does the program know where the sky ends?</p>
<p>It doesn't. It paints one pixel, then its neighbours, then theirs, as long as they have the same blue. Every beginner writes that in four lines. On a large picture these four lines crash the program.</p>
<p>So this is a small story about why they crash and how to repair it. The repair is useful far beyond painting. The same method counts islands on a map, opens the empty fields in Minesweeper, and finds cells in a photo from a microscope.</p>
<p>I like it because the first idea is right, it breaks, and you learn something when you mend it.</p>

<h3 id="a-stack-of-pixels">Six Pixels</h3>
<p>Here is a tiny picture with six white pixels and three black ones. You click on $A$:</p>
<table class="steps">
<tbody>
<tr><td>A</td><td>B</td><td>&#9632;</td></tr>
<tr><td>C</td><td>&#9632;</td><td>E</td></tr>
<tr><td>D</td><td>&#9632;</td><td>F</td></tr>
</tbody>
</table>
<p>Keep a list of pixels that you still have to look at. Paint a pixel at the moment you put it on the list. Then take one off, look at its four neighbours, and go on until the list is empty:</p>
<table class="steps">
<thead><tr><th>take off</th><th>paint and put on</th><th>list</th></tr></thead>
<tbody>
<tr><td></td><td>A</td><td>A</td></tr>
<tr><td>A</td><td>B, C</td><td>B, C</td></tr>
<tr><td>C</td><td>D</td><td>B, D</td></tr>
<tr><td>D</td><td></td><td>B</td></tr>
<tr><td>B</td><td></td><td class="result">empty</td></tr>
</tbody>
</table>
<p>$A$, $B$, $C$ and $D$ are painted. $E$ and $F$ are white too, but nobody came to them, because the black pixels are in the way.</p>
<p><b>Why paint when you put it on, and not when you take it off?</b> Otherwise a neighbour could put the same pixel on again, up to four times.</p>

<h3 id="why-it-crashes">Why the Four Lines Crash</h3>
<p>The short version looks like this. Paint the pixel, then call the same function for each of the four neighbours. It is right, and for small pictures it works.</p>
<p>But each call waits until the calls that it made are finished. In a blue sky of a million pixels, a million calls can be waiting inside each other. The computer keeps only a small space for that, and Python stops after about a thousand.</p>
<p><b>Your own list has no such limit.</b> It lies in the normal memory, and a million numbers there are a few megabytes. It is the same method. Only now you do the waiting yourself.</p>
<p>If you always take the pixel that came last, the paint runs along long snaking ways. If you take the one that came first, it spreads in rings, like a drop of ink. The result is the same.</p>

<h3 id="scanlines">Whole Rows at a Time</h3>
<p>Most areas are wide. So why put each pixel on the list alone? Paint the whole row at once, to the left and to the right, until something is in the way. Then look at the row above and the row below, and put on the list only one pixel for each piece that is still open:</p>
<img src="img/runs.svg" alt="a small maze with dark walls, filled from a red star; the area consists of 19 horizontal pieces, each with a blue outline"/>
<p>This maze has $19$ pieces, so there are $19$ entries on the list and not one for each pixel. On random pictures it was $3{,}183$ against $8{,}870$, and on real pictures with large areas you save much more. It is also faster because the computer reads memory best in a straight line.</p>
<p>Paul Heckbert described it in 1990, and paint programs do it in this way.</p>

<h3 id="all-regions-at-once">Counting Islands</h3>
<p>How many islands are on this map? Go over it pixel by pixel. Whenever you come to land that isn't painted yet, count one more and fill it. At the end you have the number, and each island has its own colour.</p>
<p>There is also a way without filling, in two passes. In the first pass each pixel takes the number of the neighbour on the left or above. If both have a number and the two differ, write down that they belong together. In the second pass, give all that belong together the same number. For the notes you take a <a href="../union-find/index.html">union-find</a>. This is good when the picture comes in row by row, as from a scanner.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Same colour as before.</b> If you click with pink into something that is pink already, stop at once. Otherwise the program never notices that a pixel is done, and it runs for ever.</p>
<p><b>Is a corner enough?</b> With four neighbours a thin diagonal line stops the paint. With eight it slips through, between two pixels that touch only at a corner. For painting take four.</p>
<p><b>Photos have no equal colours.</b> In a real sky no two pixels are quite the same. So paint everything that is close enough to the pixel you clicked on. Compare with that one, and not with the neighbour, or the paint creeps slowly from blue to white to grey.</p>
<p><b>Soft edges.</b> Letters have grey pixels at the rim, so a thin halo stays. Paint programs mix the new colour in there.</p>
<p>In general this is <a href="../bfs-dfs/index.html">breadth-first or depth-first search</a>. The pixels are the places, and two of them are joined if they touch and have the same colour. An area that hangs together is a connected component.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>fill(picture, start, colour) {
  old <- colour of start
  if old = colour: return
  paint start
  list <- start
  while list is not empty {
    p <- take one off the list
    for each of the 4 neighbours q of p {
      if q has the colour old {
        paint q
        put q on the list
      }
    }
  }
}

fill_rows(picture, start, colour) {
  list <- start
  while list is not empty {
    p <- take one off the list
    if p doesn't have the colour old: continue
    go left and right from p while it is old,
      and paint that piece
    in the row above and in the row below:
      for each open piece next to it,
        put one of its pixels on the list
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose a colour and click into the picture. You see how many pixels were painted, and how long the list would have been in both versions. Try a large open area and then a small one.</p>
'''
demo_js = ESC + r'''

const FF_COLOURS = [[245, 245, 245], [40, 40, 40], [230, 70, 60], [60, 120, 220], [70, 170, 90], [240, 190, 40]];
let ffImg = null, ffColour = 2;
function ffNew() {
    const W = 160, H = 100;
    ffImg = Array.from({ length: H }, () => new Array(W).fill(0));
    for (let k = 0; k < 18; k++) { const cx = Math.random() * W, cy = Math.random() * H, r = 6 + Math.random() * 18; for (let i = 0; i < H; i++) for (let j = 0; j < W; j++) if (Math.abs(Math.hypot(i - cy, j - cx) - r) < 1.2) ffImg[i][j] = 1; }
    for (let k = 0; k < 6; k++) { const y = Math.floor(Math.random() * H); for (let j = 0; j < W; j++) if (Math.random() < 0.97) ffImg[y][j] = 1; }
    ffPaint(); document.getElementById('ffnote').textContent = 'Click into the picture.';
}
function ffPaint() {
    const c = document.getElementById('ffc'), H = ffImg.length, W = ffImg[0].length, ctx = c.getContext('2d'), d = ctx.createImageData(W, H);
    ffImg.forEach((row, i) => row.forEach((v, j) => { const k = 4 * (i * W + j), col = FF_COLOURS[v]; d.data[k] = col[0]; d.data[k + 1] = col[1]; d.data[k + 2] = col[2]; d.data[k + 3] = 255; }));
    ctx.putImageData(d, 0, 0);
}
function ffClickAt(y, x) {
    if (ffImg[y][x] === ffColour) return;
    const a = fillStack(ffImg, y, x, ffColour), b = fillScanline(ffImg, y, x, ffColour), n = a.img.flat().filter((v, k) => v !== ffImg.flat()[k]).length;
    ffImg = b.img; ffPaint();
    const { count } = labelRegions(ffImg);
    document.getElementById('ffnote').textContent = n.toLocaleString('en-US') + ' pixels painted. On the list were ' + a.pushes.toLocaleString('en-US') + ' pixels one by one, or ' + b.pushes.toLocaleString('en-US') + ' with whole rows. The picture now has ' + count + ' separate areas.';
}
function ffInit() {
    const c = document.getElementById('ffc');
    c.addEventListener('click', ev => { const r = c.getBoundingClientRect(); ffClickAt(Math.floor((ev.clientY - r.top) * c.height / r.height), Math.floor((ev.clientX - r.left) * c.width / r.width)); });
    ffNew();
}
'''
demo_html = r'''
<div id="demo">
  colour <select onchange="ffColour = Number(this.value)"><option value="2">red</option><option value="3">blue</option><option value="4">green</option><option value="5">yellow</option><option value="0">white</option></select>
  <button onClick="ffNew()">New picture</button>
  <div><canvas id="ffc" width="160" height="100" style="width: 480px; max-width: 100%; image-rendering: pixelated; cursor: crosshair;"></canvas></div>
  <p id="ffnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/B978-0-08-050753-8.50058-9">A Seed Fill Algorithm</a> - Heckbert (1990), Graphics Gems.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/321356.321357">Sequential Operations in Digital Picture Processing</a> - Rosenfeld and Pfaltz (1966), Journal of the ACM: two-pass labelling.</li>',
]
page('flood-fill/index.html', 'Flood Fill', body, 'cores/flood-fill.js', demo_js, demo_html, 'ffInit(); ffClickAt(50, 80);', further)
