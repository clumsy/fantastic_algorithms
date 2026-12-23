import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You click into the sky with the paint bucket, and the sky turns pink, right up to
the edge of the roofs. Behind it are four lines: colour this pixel, then do the same
with its four neighbours. On a large picture these four lines crash the program.
Why, and what can you do about it?</p>
<p>This post describes flood fill, the paint bucket of every drawing program: recolour the connected region of same-coloured pixels around a
clicked pixel. It is graph search on the grid of pixels, with each pixel joined to its four or eight neighbours, so it is
<a href="../bfs-dfs/index.html">Breadth-First and Depth-First Search</a> in disguise; the scanline variant makes it fast by filling whole runs of a
row at once, and labelling all regions at once turns it into connected components.</p>
<p>The same algorithm counts islands on a map, finds the
cells of a game board a move reaches, segments objects in a binary image, and selects regions with the magic wand.</p>
<p>I like it because the
textbook version, a recursive function of four lines, is exactly the one that crashes on a large image, and the fix teaches how to turn recursion
into an explicit stack.</p>

<h3 id="a-stack-of-pixels">A Stack of Pixels</h3>
<p>Recolour the seed and push it. Then repeatedly pop a pixel and push each neighbour that still has the old colour, recolouring it at once so
it is not pushed twice. Every pixel of the region is pushed exactly once, so the fill takes time proportional to the region. A recursive
version does the same with the call stack, but a region of a million pixels can need a million nested calls, far more than most languages
allow; an explicit stack or a queue has no such limit.</p>
<p>A stack fills depth-first, in long snaking paths, and a queue breadth-first, in rings
around the seed: the result is the same region.</p>
<p>Which pixels count as connected matters. With four neighbours, regions touching only at a corner stay separate; with eight, a diagonal
line of pixels no longer stops a fill. Image analysis usually pairs the two: 4-connectivity for regions and 8-connectivity for the background around them, or the other way round, so that a closed curve really separates an inside from an outside.</p>

<h3 id="scanlines">Scanlines</h3>
<p>Heckbert's scanline fill pops a pixel and fills its whole horizontal run, left and right until the colour changes. Then it scans the rows
just above and below that run and pushes one pixel for every run of the old colour it finds there:</p>
<img src="img/runs.svg" alt="a maze-like region bounded by dark walls, filled from a red star; each of its 19 horizontal runs is outlined in blue, each pushed once instead of its pixels one by one" style="display: block; width: 60%; margin: 2em auto;"/>
<p>Runs are usually much longer than one pixel, so the stack holds far less, and the inner loop walks along memory in order, which is fast. In the
demo's tests the scanline fill pushed $3{,}183$ runs where the pixel fill pushed $8{,}870$ pixels, on the same regions of random images.</p>

<h3 id="all-regions-at-once">All Regions at Once</h3>
<p>To label every region, filling from every unlabelled pixel works, but two passes are enough. The first pass goes row by row and gives each pixel
the label of its upper or left neighbour of the same colour, or a new label; when both match with different labels, the two labels are the same
region, which a <a href="../union-find/index.html">Union-Find</a> structure records. The second pass replaces every label by its union-find root.
This is how connected components are counted in image analysis, and it touches every pixel twice, whatever the shapes of the regions.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>fill(img, seed, colour) {
  old <- img[seed]; if old = colour: return
  img[seed] <- colour; stack <- [seed]
  while stack is not empty {
    p <- pop(stack)
    for each neighbour q of p with img[q] = old: img[q] <- colour; push(stack, q)
  }
}

scanline_fill(img, seed, colour) {
  stack <- [seed]
  while stack is not empty {
    (y, x) <- pop(stack); if img[y][x] != old: continue
    extend x left and right to the run [l, r] of old colour; colour it
    for each row y - 1 and y + 1: push one pixel of every run of old colour within [l, r]
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click anywhere on the picture to fill that region with the chosen colour. The line below counts the pixels recoloured and the pushes each method
would make.</p>
'''
demo_js = ESC + r'''

const FF_COLOURS = [[245, 245, 245], [40, 40, 40], [230, 70, 60], [60, 120, 220], [70, 170, 90], [240, 190, 40]];
let ffImg = null, ffColour = 2;
function ffNew() {
    const W = 160, H = 100;
    ffImg = Array.from({ length: H }, () => new Array(W).fill(0));
    for (let k = 0; k < 18; k++) { const cx = Math.random() * W, cy = Math.random() * H, r = 6 + Math.random() * 18; for (let i = 0; i < H; i++) for (let j = 0; j < W; j++) if (Math.abs(Math.hypot(i - cy, j - cx) - r) < 1.2) ffImg[i][j] = 1; }
    for (let k = 0; k < 6; k++) { const y = Math.floor(Math.random() * H); for (let j = 0; j < W; j++) if (Math.random() < 0.97) ffImg[y][j] = 1; }
    ffPaint(); document.getElementById('ffnote').textContent = 'Click a region.';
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
    document.getElementById('ffnote').textContent = 'Recoloured ' + n.toLocaleString('en-US') + ' pixels: the pixel fill pushed ' + a.pushes.toLocaleString('en-US') + ', the scanline fill ' + b.pushes.toLocaleString('en-US') + ' runs. The picture now has ' + count + ' regions.';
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
