import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A photo is too wide for its frame. If you squeeze it, everybody gets thin. If you
cut off the edge, somebody is missing. But between the people there is a lot of sky.
Couldn't you take away just that, a thin wiggly strip at a time, and push the rest
together?</p>
<p>This post describes seam carving, Shai Avidan and Ariel Shamir's 2007 way of resizing an image without squashing what is in it. Instead of
scaling every column, it removes, one at a time, the connected path of pixels from top to bottom that runs through the least detail: across
sky, sea or blank wall rather than through faces and buildings. Each removal narrows the image by one pixel, and the important parts keep
their shape. It made "content-aware scale" in Photoshop, and it is a nice example of an image problem that is really a shortest-path problem.</p>
<p>I like it because the whole method is one dynamic program, and it can be watched working.</p>

<h3 id="energy-and-seams">Energy and Seams</h3>
<p>Give every pixel an <em>energy</em>, how much the image changes there: here the absolute differences of brightness between its left and right
neighbours and between its upper and lower ones. A vertical <em>seam</em> takes one pixel from every row, each in the same column as the one
above or next to it, so that removing it leaves a connected image. The best seam is the one with the least total energy.</p>
<p>There are about $3^H$ seams in an image $H$ pixels tall, but the cheapest one ending at a pixel is that pixel's energy plus the cheapest one
ending at one of the three pixels above it:
$$M[i][j] = e[i][j] + \min(M[i-1][j-1],\ M[i-1][j],\ M[i-1][j+1]).$$
Fill $M$ row by row, take the smallest entry of the last row, and walk back up through the choices: $O(WH)$ for the whole image, the same
shape of <a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a> as edit distance. The demo's tests check it against every seam of
$300$ small tables:</p>
<img src="img/table.svg" alt="left: a 5 by 6 grid of pixel energies; right: the table M where each entry is the pixel's energy plus the smallest of the three entries above it; the cheapest seam, with total 10, is traced in red from the bottom-left corner up through the entries 8, 5, 3 and 2" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="carving">Carving</h3>
<p>To make an image $k$ pixels narrower, remove the cheapest seam, recompute the energy along it, and repeat $k$ times. To make it shorter,
do the same on the transposed image. In the tests, removing $40$ seams from a $100 \times 60$ scene kept all $249$ pixels of the bright disc in
it, while scaling the width kept only $148$. Enlarging works the other way: find the $k$ cheapest seams and duplicate each of them, averaging with
its neighbours.</p>
<p>The method fails when the image has no unimportant regions: removing seams from a crowd or a dense texture has to cut through something,
and the cuts show as bent lines and broken shapes.</p>
<p>The energy can be changed to protect or remove things, by adding a large value over a face
to keep it, or a large negative value over an object to make the seams eat it first, which removes objects from photos. Rubinstein, Shamir and
Avidan's <em>forward energy</em> of 2008 counts the new edges a removal would create instead of the energy removed, which avoids many artefacts.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>cheapest_seam(e[0..H-1][0..W-1]) {
  M[0] <- e[0]
  for i in 1 .. H-1, j in 0 .. W-1:
    M[i][j] <- e[i][j] + min(M[i-1][j-1], M[i-1][j], M[i-1][j+1])    # skipping columns outside
  j <- the column of the smallest M[H-1][j]
  for i from H-1 down to 0: seam[i] <- j; j <- the column above that gave the minimum
}

carve(img, k) {
  repeat k times: remove cheapest_seam(energy(img)) from img
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Move the slider to narrow the picture. The top shows the seams removed so far in red on the original, the bottom left the carved picture,
and the bottom right the same width by plain scaling. The house is brick, so it has energy everywhere; a house painted in one flat colour
would have none inside its walls, and the seams would cut straight through it.</p>
'''
demo_js = ESC + r'''

let scImg = null, scCarved = [], scSeams = [];
function scMake() {
    const W = 200, H = 110;
    scImg = Array.from({ length: H }, (_, i) => Array.from({ length: W }, (_, j) => {
        const sun = Math.hypot(i - 30, j - 150) < 15, house = j > 40 && j < 80 && i > 50 && i < 90, roof = i > 30 && i <= 50 && Math.abs(j - 60) < (i - 30) + 1;
        if (sun) { const d = Math.hypot(i - 30, j - 150); return [250, 225 - d * 3, 40 + d * 4]; }
        if (house) { if (j > 52 && j < 66 && i > 62 && i < 76) return [70, 110, 160]; const mortar = i % 5 === 0 || (j + (Math.floor(i / 5) % 2) * 4) % 8 === 0; return mortar ? [225, 215, 200] : [190, 75, 55]; }
        if (roof) return (i + j) % 4 < 2 ? [110, 60, 50] : [90, 45, 40];
        if (i >= 90) return [70 + ((i * 7 + j * 3) % 4) * 8, 130 + ((i * 5 + j) % 3) * 6, 60];
        return [150 + i * 0.6, 195 + i * 0.4, 240];
    }));
    scCarved = [scImg]; scSeams = [];
}
function scPaint(id, img, seams) {
    const c = document.getElementById(id), H = img.length, W = img[0].length; c.width = W; c.height = H; c.style.width = (2 * W) + 'px';
    const ctx = c.getContext('2d'), d = ctx.createImageData(W, H);
    img.forEach((row, i) => row.forEach((p, j) => { const k = 4 * (i * W + j); d.data[k] = p[0]; d.data[k + 1] = p[1]; d.data[k + 2] = p[2]; d.data[k + 3] = 255; }));
    if (seams) seams.forEach(s => s.forEach((j, i) => { const k = 4 * (i * W + j); d.data[k] = 230; d.data[k + 1] = 20; d.data[k + 2] = 20; }));
    ctx.putImageData(d, 0, 0);
}
function scRun() {
    if (!scImg) scMake();
    const k = Number(document.getElementById('sck').value);
    // carve incrementally, keeping every intermediate width; map each seam back to the original columns for the overlay
    while (scCarved.length <= k) {
        const cur = scCarved[scCarved.length - 1], { seam } = cheapestSeam(energy(cur));
        scCarved.push(removeSeam(cur, seam)); scSeams.push(seam);
    }
    const W = scImg[0].length, H = scImg.length, idx = Array.from({ length: H }, () => Array.from({ length: W }, (_, j) => j)), orig = [];
    for (let t = 0; t < k; t++) { const s = scSeams[t]; orig.push(s.map((j, i) => idx[i][j])); for (let i = 0; i < H; i++) idx[i].splice(s[i], 1); }
    scPaint('scorig', scImg, orig); scPaint('sccarve', scCarved[k]); scPaint('scscale', scaleWidth(scImg, W - k));
    document.getElementById('scnote').textContent = 'Width ' + (W - k) + ' of ' + W + ': ' + k + ' seams removed.';
}
'''
demo_html = r'''
<div id="demo">
  remove <input id="sck" type="range" min="0" max="100" value="40" oninput="scRun()"/> seams
  <div><canvas id="scorig" style="image-rendering: pixelated;"></canvas></div>
  <div style="display: flex; gap: 1em; flex-wrap: wrap;"><canvas id="sccarve" style="image-rendering: pixelated;"></canvas><canvas id="scscale" style="image-rendering: pixelated;"></canvas></div>
  <p id="scnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/1276377.1276390">Seam Carving for Content-Aware Image Resizing</a> - Avidan and Shamir (2007), SIGGRAPH.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/1360612.1360615">Improved Seam Carving for Video Retargeting</a> - Rubinstein, Shamir and Avidan (2008), SIGGRAPH: forward energy.</li>',
]
page('seam-carving/index.html', 'Seam Carving', body, 'cores/seam-carving.js', demo_js, demo_html, 'scRun();', further)
