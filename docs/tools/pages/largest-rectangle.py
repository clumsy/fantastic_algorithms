import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Along a street the houses stand wall to wall, some high and some low. For a festival you want to hang one large banner across their fronts. It must not stick out over any roof. How large can it be?</p>
<p>A high banner has to be narrow, because soon a lower house comes. A wide one is only as high as the lowest house behind it. Somewhere in between is the best.</p>
<p>You could try every first house with every last one. For six houses that is $21$ banners. For a million houses it is $500$ thousand million, and nobody wants to wait that long.</p>
<p>It can be done in one walk down the street. For a million houses my browser needs a hundredth of a second.</p>
<p>I like it because every house only has to wait. When its moment comes, it knows its answer at once.</p>

<h3 id="the-stack">Six Houses</h3>
<p>Here are six houses with $3, 5, 6, 1, 4$ and $2$ floors:</p>
<img src="img/histogram.svg" alt="six houses side by side with 3, 5, 6, 1, 4 and 2 floors; a blue banner five floors high hangs across the second and the third house"/>
<p>The best banner is always exactly as high as one of the houses. If it weren't, you could make it a bit higher. So ask each house, how wide can a banner of <em>your</em> height be? It goes to the left and to the right until a lower house comes.</p>
<p>Now walk from left to right. Each house waits until a lower one comes, because that is where its banner has to end:</p>
<table class="steps words">
<thead><tr><th>you come to</th><th>who is done, and with what</th><th>who waits</th></tr></thead>
<tbody>
<tr><td>3</td><td></td><td>3</td></tr>
<tr><td>5</td><td></td><td>3, 5</td></tr>
<tr><td>6</td><td></td><td>3, 5, 6</td></tr>
<tr><td>1</td><td>6 × 1 = 6, <b>5 × 2 = 10</b>, 3 × 3 = 9</td><td>1</td></tr>
<tr><td>4</td><td></td><td>1, 4</td></tr>
<tr><td>2</td><td>4 × 1 = 4</td><td>1, 2</td></tr>
<tr><td>the end</td><td>2 × 2 = 4, 1 × 6 = 6</td><td></td></tr>
</tbody>
</table>
<p>The best is $10$. That is the banner in the picture.</p>

<h3 id="both-ends">How Does a House Know Its Width?</h3>
<p>Look at the fourth row. The house with one floor comes, and three houses are done at once. Take the one with $5$ floors. Its banner ends on the right just before the new house. And on the left? <b>Just after the one that waits before it,</b> here the house with $3$ floors.</p>
<p>That is no accident. The waiting ones are always sorted, the lowest at the front and the highest at the back. If somebody between the $3$ and the $5$ had been lower than $5$, they would still be waiting there. So all in between were higher, and the banner fits across them.</p>
<p>Therefore each house needs to look at only one neighbour in the queue. And it joins the queue once and leaves it once. That is why one walk is enough.</p>
<p>The last to come is the first to go. Such a pile is called a stack. At the end of the street imagine a house with no floors. Then all who still wait get their turn.</p>

<h3 id="grids">The Largest Free Place</h3>
<p>It also works for a room. The floor is made of tiles, and on some of them there is something in the way. How large a carpet fits in between?</p>
<p>Go through the room row by row. For each column count how many free tiles lie one behind the other, up to this row. Those are your houses. The largest banner is then the largest carpet that ends at this row. Do it for every row and keep the best. <a href="../histogram-method/index.html">Another post</a> goes through this step by step.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Many questions are about "until somebody lower comes":</p>
<ul>
<li><b>The largest rectangle under a row of bars.</b> Take this.</li>
<li><b>For each day, how long until it gets warmer?</b> That is the same queue, only turned round. You don't calculate an area but count days.</li>
<li><b>The lowest value in a window that moves along.</b> Then the ones at the front have to leave too. See <a href="../monotonic-queue/index.html">the queue with two ends</a>.</li>
<li><b>Only a few houses, and only once.</b> Then try all pairs. It is three lines, and nobody can get it wrong.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't forget the end.</b> In a street that only goes up, nobody is ever done. All of them wait until the end, and if you stop there, the result is nothing.</p>
<p><b>Two houses of the same height.</b> When the second one comes, the first is done, and its banner is too narrow. That is all right. The second one reaches back over it and finds the full width.</p>
<p><b>Remember places, not heights.</b> In the queue you write down the number of the house. You can look up the height, but you need the place for the width.</p>
<p><b>The queue is empty?</b> Then nobody before was lower, and the banner goes back to the first house of the street.</p>
<p>In books this is the largest rectangle in a histogram, and a queue that stays sorted is a monotonic stack. It is also a favourite question in job interviews.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>largest_banner(height[1..n]) {
  waiting <- empty pile
  best <- 0
  for i in 1 .. n + 1 {
    h <- height[i], or -1 if i = n + 1    # the end
    while the top of waiting is at least h high {
      j <- take the top off
      first <- 1 + the new top, or 1 if there is none
      best <- max(best, height[j] * (i - first))
    }
    put i on top of waiting
  }
  return best
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type in heights and walk down the street step by step. Then try a street that only goes up, such as $1, 2, 3, 4, 5$. When is the first house done? Below it is a room, and you see the largest free place in it.</p>
'''
demo_js = ESC + r'''

const LR_CODE = ['for each house i, and the end', '  while the last one waiting is not lower than i', '    it is done: from the one before it to i', '  i waits', 'the best of all'];
let lrPlayer = null;
function lrDrawStep(f) {
    const h = lrPlayer.h, max = Math.max(1, ...h), bw = Math.min(50, 560 / Math.max(1, h.length)), H = 180, W = bw * h.length + 10, Y = v => H - v / max * (H - 10);
    const onStack = new Set(f.stack);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (H + 22) + '" width="' + Math.min(600, W) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="houses side by side, with those that wait in blue">';
    h.forEach((v, i) => svg += '<rect x="' + (5 + i * bw) + '" y="' + Y(v) + '" width="' + bw + '" height="' + (H - Y(v)) + '" fill="' + (onStack.has(i) ? '#dde6ff' : '#e8e8e8') + '" stroke="' + (i === f.i ? 'darkorange' : 'black') + '" stroke-width="' + (i === f.i ? 3 : 1) + '"/><text x="' + (5 + i * bw + bw / 2) + '" y="' + (H + 16) + '" text-anchor="middle" font-size="12" fill="gray">' + (i + 1) + '</text>');
    const box = (b, col, dash) => b && b.area ? '<rect x="' + (5 + b.left * bw) + '" y="' + Y(b.height) + '" width="' + (b.right - b.left) * bw + '" height="' + (H - Y(b.height)) + '" fill="none" stroke="' + col + '" stroke-width="2.5"' + (dash ? ' stroke-dasharray="6,4"' : '') + '/>' : '';
    svg += box(f.best, 'red', false) + box(f.cand, 'blue', true);
    return svg + '</svg>';
}

// the question before a step (player.js)
function lrAsk(f, g) {
    const h = lrPlayer.h, top = f.stack[f.stack.length - 1];
    if ((f.line !== 0 && f.line !== 2) || top === undefined || f.i >= h.length) return null;
    return { q: 'House ' + (top + 1) + ' with ' + h[top] + ' floors waits last. House ' + (f.i + 1) + ' has ' + h[f.i] + '. What happens now?', a: ['house ' + (top + 1) + ' is done', 'house ' + (f.i + 1) + ' waits too'], right: g.line === 2 ? 0 : 1,
        why: 'A house is done when one comes that isn’t higher, because its banner has to end there.' };
}

function lrHist() {
    const h = document.getElementById('lrh').value.split(/[\s,]+/).map(Number).filter(x => Number.isFinite(x) && x >= 0);
    const b = largestRectangle(h), max = Math.max(1, ...h), W = 600, bw = Math.min(50, W / Math.max(1, h.length)), H = 180;
    let svg = '<svg viewBox="0 0 ' + (bw * h.length + 10) + ' ' + (H + 20) + '" width="' + Math.min(W, bw * h.length + 10) + '" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    h.forEach((v, i) => svg += '<rect x="' + (5 + i * bw) + '" y="' + (H - v / max * (H - 10)) + '" width="' + bw + '" height="' + v / max * (H - 10) + '" fill="#e8e8e8" stroke="black"/><text x="' + (5 + i * bw + bw / 2) + '" y="' + (H + 15) + '" text-anchor="middle" font-size="11" fill="gray">' + v + '</text>');
    if (b.area) svg += '<rect x="' + (5 + b.left * bw) + '" y="' + (H - b.height / max * (H - 10)) + '" width="' + (b.right - b.left) * bw + '" height="' + b.height / max * (H - 10) + '" fill="none" stroke="red" stroke-width="2.5"/>';
    document.getElementById('lrout').innerHTML = svg + '</svg><p>The largest banner has <b>' + b.area + '</b> squares. It is ' + b.height + ' high and goes ' + (b.right - b.left === 1 ? 'across house ' + b.right : 'from house ' + (b.left + 1) + ' to ' + b.right) + '.</p>';
    if (!lrPlayer) lrPlayer = new Player(document.getElementById('lrplayer'), { code: LR_CODE, frames: [], draw: lrDrawStep, ask: lrAsk });
    lrPlayer.h = h.slice(0, 16);                                   // read by lrDrawStep
    lrPlayer.load(largestRectangleSteps(lrPlayer.h));
}
function lrGrid() {
    const R = 14, Cc = 28, g = Array.from({ length: R }, () => Array.from({ length: Cc }, () => Math.random() < 0.8 ? 1 : 0)), b = largestOnesRectangle(g);
    let html = '<table style="border-collapse: collapse; margin: 1em auto;">';
    g.forEach((row, r) => { html += '<tr>' + row.map((v, c) => { const inR = r >= b.top && r < b.bottom && c >= b.left && c < b.right; return '<td style="width: 0.9em; height: 0.9em; padding: 0; border: 1px solid #ccc; background: ' + (inR ? '#ff8080' : v ? '#ffffff' : '#444') + ';"></td>'; }).join('') + '</tr>'; });
    document.getElementById('lrgrid').innerHTML = html + '</table><p>On the dark tiles something is in the way. The largest free place is red, with ' + (b.bottom - b.top) + ' × ' + (b.right - b.left) + ' = ' + b.area + ' tiles.</p>';
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>floors <input type="text" id="lrh" value="3 5 6 1 4 2" size="30" oninput="lrHist()" /></label>
  <div id="lrout"></div>
  <p>Houses that wait are light blue, and the one you come to has an orange edge. The dashed banner belongs to the house that is done, and the red one is the best so far. Only the first $16$ houses are shown.</p>
  <div id="lrplayer"></div>
  <button onClick="lrGrid()">Another room</button>
  <div id="lrgrid"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://leetcode.com/problems/largest-rectangle-in-histogram/">Largest Rectangle in Histogram</a> - LeetCode 84.</li>',
 '<li><a rel="external" href="https://leetcode.com/problems/maximal-rectangle/">Maximal Rectangle</a> - LeetCode 85, the grid version.</li>',
]
page('largest-rectangle/index.html', 'Largest Rectangle in a Histogram', body, 'cores/largest-rectangle.js', demo_js, demo_html, 'lrHist(); lrGrid();', further)
