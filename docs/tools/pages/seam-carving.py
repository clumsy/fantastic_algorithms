import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A photo is too wide for its frame. If you squeeze it, everybody gets thin. If you cut off the edge, somebody is missing. But between the people there is a lot of sky. Couldn't you take away just that?</p>
<p>You can. Take away a thin wiggly line of pixels from top to bottom, where nothing is going on. Push the two sides together. Then take away the next one. After a hundred lines the picture is narrower, and everybody still looks as before.</p>
<p>Shai Avidan and Ariel Shamir showed this at a conference in 2007. Their film went round the world within days, and soon it was in Photoshop.</p>
<p>I like it because it looks like magic, and it is really the same as finding the cheapest way through a table of numbers.</p>

<h3 id="energy-and-seams">Three Rows of Pixels</h3>
<p>First give every pixel a number that says how much is going on there. In the middle of a blue sky it is almost zero. At the edge of a face it is large. You get it by comparing a pixel with its neighbours. How different are left and right? And above and below?</p>
<p>Then look for a line from top to bottom that costs as little as possible. In every row it takes one pixel. From one row to the next it may go straight down or one step to the side. Here are three rows:</p>
<table class="steps">
<thead><tr><th colspan="4">what each pixel costs</th></tr></thead>
<tbody>
<tr><td>5</td><td>8</td><td class="result">2</td><td>9</td></tr>
<tr><td>7</td><td class="result">1</td><td>6</td><td>3</td></tr>
<tr><td>4</td><td>9</td><td class="result">2</td><td>7</td></tr>
</tbody>
</table>
<p>With so few pixels you see it at once. $2 + 1 + 2 = 5$. But a photo has thousands of rows, and there are more lines than atoms in the universe.</p>

<h3 id="the-cheapest-line">Row by Row</h3>
<p>So don't look at whole lines. <b>For each pixel, ask what the cheapest line costs that ends there.</b> In the first row that is the pixel itself. In every other row it is the pixel plus the cheapest of the three above it:</p>
<table class="steps">
<thead><tr><th colspan="4">the cheapest line that ends here</th></tr></thead>
<tbody>
<tr><td>5</td><td>8</td><td class="result">2</td><td>9</td></tr>
<tr><td>12</td><td class="result">3</td><td>8</td><td>5</td></tr>
<tr><td>7</td><td>12</td><td class="result">5</td><td>12</td></tr>
</tbody>
</table>
<p>Take the second row. The $1$ has $5$, $8$ and $2$ above it. The cheapest is $2$, so $1 + 2 = 3$.</p>
<p>In the last row look for the smallest number. It is $5$. Then go back up. Which of the three above did it come from? From the $3$, and that came from the $2$. That is the line.</p>
<p>Every pixel costs one addition and a look at three numbers. For a photo with ten million pixels that is a fraction of a second. Here is a larger table, worked out in the same way:</p>
<img src="img/table.svg" alt="left: a table of five rows and six columns with what each pixel costs; right: the cheapest line that ends at each pixel; the cheapest line of all costs 10 and is red, from the bottom left corner up to the top"/>
<p>This way of thinking is called <a href="../dynamic-programming/index.html">dynamic programming</a>. It is also a shortest way through a map, where you can only go down.</p>

<h3 id="carving">Again and Again</h3>
<p>Take the line out, and the picture is one pixel narrower. Now work out the costs again near the line, because there are new neighbours, and look for the next one.</p>
<p><b>To make it lower</b>, lay the picture on its side and do the same.</p>
<p><b>To make it wider</b>, find the hundred cheapest lines and double each of them. Don't take the same one a hundred times, or you get an ugly smear.</p>
<p><b>To protect a face</b>, make all its pixels very expensive. No line will go through it.</p>
<p><b>To make somebody disappear</b>, make his pixels cheaper than free. All lines will rush through him, and after a while he is gone. This works, and it is a little spooky.</p>
<p>In our test we took $40$ lines out of a picture with a bright ball. All $249$ pixels of the ball were still there. When we squeezed the picture, only $148$ were left.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>It needs something boring.</b> In a crowd or a wood, something is going on everywhere. Then every line cuts through somebody, and you see it. Look at the cost of the cheapest line. When it jumps up, stop.</p>
<p><b>Straight lines get bent.</b> A house or a railing doesn't forgive that. People see a crooked window at once, while a changed cloud bothers nobody.</p>
<p><b>Smooth skin looks cheap.</b> A cheek has hardly any detail, so lines like to go through faces. Find the faces first and protect them.</p>
<p><b>A cut makes new edges.</b> A pixel may be cheap, but its two neighbours don't fit together. A better version from 2008 asks what the cut will look like, and not what it takes away.</p>
<p><b>For a small change, mix.</b> Squeeze a little, cut a little, and take a few lines. Nobody will notice any of the three.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>cheapest_line(cost) {            # rows 0..H-1
  best[0] <- cost[0]
  for each row i from 1 on, each column j {
    k <- the cheapest of best[i-1] at
         j - 1, j and j + 1
    best[i][j] <- cost[i][j] + best[i-1][k]
    from[i][j] <- k
  }
  j <- the cheapest column in the last row
  for i from H - 1 down to 0 {
    line[i] <- j
    j <- from[i][j]
  }
  return line
}

narrower(picture, n) {
  repeat n times {
    cost <- for each pixel: how different its
            left and right neighbours are,
            plus those above and below
    take cheapest_line(cost) out of picture
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Move the slider to make the picture narrower. Above you see in red which lines were taken out. Below on the left is the result, and on the right the same picture simply squeezed. Look at the ball, and then at the house.</p>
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
    document.getElementById('scnote').textContent = k + ' lines taken out, ' + (W - k) + ' of ' + W + ' columns are left.';
}
'''
demo_html = r'''
<div id="demo">
  take out <input id="sck" type="range" min="0" max="100" value="40" oninput="scRun()"/> lines
  <div><canvas id="scorig" style="image-rendering: pixelated;"></canvas></div>
  <div style="display: flex; gap: 1em; flex-wrap: wrap;"><canvas id="sccarve" style="image-rendering: pixelated;"></canvas><canvas id="scscale" style="image-rendering: pixelated;"></canvas></div>
  <p id="scnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/1276377.1276390">Seam Carving for Content-Aware Image Resizing</a> - Avidan and Shamir (2007), SIGGRAPH.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/1360612.1360615">Improved Seam Carving for Video Retargeting</a> - Rubinstein, Shamir and Avidan (2008), SIGGRAPH: forward energy.</li>',
]
page('seam-carving/index.html', 'Seam Carving', body, 'cores/seam-carving.js', demo_js, demo_html, 'scRun();', further)
