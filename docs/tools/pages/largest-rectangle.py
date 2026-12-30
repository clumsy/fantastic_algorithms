import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Houses of different heights stand wall to wall along a street. What is
the largest rectangular banner that fits on their fronts without
sticking out over a roof? A tall banner has to be narrow, and a wide one
is only as tall as the lowest house behind it.</p>
<p>This is the largest rectangle in a histogram. The same algorithm
finds the largest all-ones rectangle in a binary grid. Trying every pair of left and right ends is quadratic; a
stack of increasing bars does it in one linear pass. The grid version,
a histogram per row, finds the largest empty area on a floor plan or in
an image mask in time linear in the number of cells. These are LeetCode
problems 84 and 85. I'm fond of it because each bar learns its left and
right limits at the moment it is popped.</p>

<h3 id="the-stack">The Stack</h3>
<p>The largest rectangle has the height of its lowest bar, and extends
left and right until a lower bar stops it. So for each bar, find the
nearest lower bar on each side. Walk the bars left to right with a stack
of indices whose heights increase. When the next bar is lower than the
top of the stack, the top has found its right limit; and its left limit
is the bar just below it on the stack, since everything between them
was taller. Pop it, record its rectangle, and repeat. A sentinel bar of
height $-1$ at the end empties the stack.</p>
<img src="img/histogram.svg" alt="a histogram of eight bars; the largest rectangle has height 5 over the bars of height 5 and 6" style="display: block; width: 50%; margin: 2em auto;"/>
<p>Here the bar of height $2$ at position $4$ pops $6$ and then $5$. The
$6$ is shut in between the $5$ on its left and the $2$ on its right, so
its rectangle is just itself, area $6$. The $5$ is lower and reaches
further: the $5$'s rectangle spans positions $2$ and $3$, area $10$, the
largest. Every bar is pushed and popped once, so the pass is linear.
On $10^6$ random bars it took $11$ milliseconds in Node.</p>

<h3 id="grids">Grids</h3>
<p>For the largest all-ones rectangle in a $0/1$ grid, process rows top
to bottom and keep, for every column, the number of consecutive ones
ending at the current row. Those counts form a histogram whose largest
rectangle is the largest all-ones rectangle with its bottom edge on that
row. One histogram pass per row gives $O(\text{rows} \times
\text{cols})$ in total. <a href="../histogram-method/index.html">Histogram Method</a> works this through, and uses the same stack to count all
the all-ones rectangles and find the largest square.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>largest_rectangle(h) {
  stack <- []; best <- 0
  for i in 0 .. n {                      # h[n] = -1, a sentinel
    while stack not empty and h[top] >= h[i] {
      let j = pop(stack)
      let left = (stack empty) ? 0 : top + 1
      best <- max(best, h[j] * (i - left))
    }
    push i
  }
  return best
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter bar heights, or draw a random grid and find its
largest all-ones rectangle.</p>
'''
demo_js = ESC + r'''

const LR_CODE = ['for i in 0 .. n {                  // h[n] = -1, a sentinel', '  while stack not empty and h[top] >= h[i] {', '    pop j: height h[j], from the new top + 1 to i - 1', '  push i', 'return the best area'];
let lrPlayer = null;
function lrDrawStep(f) {
    const h = lrPlayer.h, max = Math.max(1, ...h), bw = Math.min(50, 560 / Math.max(1, h.length)), H = 180, W = bw * h.length + 10, Y = v => H - v / max * (H - 10);
    const onStack = new Set(f.stack);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (H + 22) + '" width="' + Math.min(600, W) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a histogram with the stack of bars">';
    h.forEach((v, i) => svg += '<rect x="' + (5 + i * bw) + '" y="' + Y(v) + '" width="' + bw + '" height="' + (H - Y(v)) + '" fill="' + (onStack.has(i) ? '#dde6ff' : '#e8e8e8') + '" stroke="' + (i === f.i ? 'darkorange' : 'black') + '" stroke-width="' + (i === f.i ? 3 : 1) + '"/><text x="' + (5 + i * bw + bw / 2) + '" y="' + (H + 16) + '" text-anchor="middle" font-size="12" fill="gray">' + i + '</text>');
    const box = (b, col, dash) => b && b.area ? '<rect x="' + (5 + b.left * bw) + '" y="' + Y(b.height) + '" width="' + (b.right - b.left) * bw + '" height="' + (H - Y(b.height)) + '" fill="none" stroke="' + col + '" stroke-width="2.5"' + (dash ? ' stroke-dasharray="6,4"' : '') + '/>' : '';
    svg += box(f.best, 'red', false) + box(f.cand, 'blue', true);
    return svg + '</svg>';
}

// the question before a step (player.js)
function lrAsk(f, g) {
    const h = lrPlayer.h, top = f.stack[f.stack.length - 1];
    if ((f.line !== 0 && f.line !== 2) || top === undefined || f.i >= h.length) return null;
    return { q: 'Bar ' + top + ' is on top of the stack, with height ' + h[top] + '. Bar ' + f.i + ' has height ' + h[f.i] + '. What happens now?', a: ['pop bar ' + top, 'push bar ' + f.i], right: g.line === 2 ? 0 : 1,
        why: 'A bar is popped when one arrives that isn’t higher, because its rectangle ends there.' };
}

function lrHist() {
    const h = document.getElementById('lrh').value.split(/[\s,]+/).map(Number).filter(x => Number.isFinite(x) && x >= 0);
    const b = largestRectangle(h), max = Math.max(1, ...h), W = 600, bw = Math.min(50, W / Math.max(1, h.length)), H = 180;
    let svg = '<svg viewBox="0 0 ' + (bw * h.length + 10) + ' ' + (H + 20) + '" width="' + Math.min(W, bw * h.length + 10) + '" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    h.forEach((v, i) => svg += '<rect x="' + (5 + i * bw) + '" y="' + (H - v / max * (H - 10)) + '" width="' + bw + '" height="' + v / max * (H - 10) + '" fill="#e8e8e8" stroke="black"/><text x="' + (5 + i * bw + bw / 2) + '" y="' + (H + 15) + '" text-anchor="middle" font-size="11" fill="gray">' + v + '</text>');
    if (b.area) svg += '<rect x="' + (5 + b.left * bw) + '" y="' + (H - b.height / max * (H - 10)) + '" width="' + (b.right - b.left) * bw + '" height="' + b.height / max * (H - 10) + '" fill="none" stroke="red" stroke-width="2.5"/>';
    document.getElementById('lrout').innerHTML = svg + '</svg><p>Largest rectangle: area <b>' + b.area + '</b>, height ' + b.height + ', bars ' + b.left + ' to ' + (b.right - 1) + '.</p>';
    if (!lrPlayer) lrPlayer = new Player(document.getElementById('lrplayer'), { code: LR_CODE, frames: [], draw: lrDrawStep, ask: lrAsk });
    lrPlayer.h = h.slice(0, 16);                                   // read by lrDrawStep
    lrPlayer.load(largestRectangleSteps(lrPlayer.h));
}
function lrGrid() {
    const R = 14, Cc = 28, g = Array.from({ length: R }, () => Array.from({ length: Cc }, () => Math.random() < 0.8 ? 1 : 0)), b = largestOnesRectangle(g);
    let html = '<table style="border-collapse: collapse; margin: 1em auto;">';
    g.forEach((row, r) => { html += '<tr>' + row.map((v, c) => { const inR = r >= b.top && r < b.bottom && c >= b.left && c < b.right; return '<td style="width: 0.9em; height: 0.9em; padding: 0; border: 1px solid #ccc; background: ' + (inR ? '#ff8080' : v ? '#ffffff' : '#444') + ';"></td>'; }).join('') + '</tr>'; });
    document.getElementById('lrgrid').innerHTML = html + '</table><p>Largest all-ones rectangle (red): ' + (b.bottom - b.top) + ' × ' + (b.right - b.left) + ' = ' + b.area + ' cells. Dark cells are zeros.</p>';
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>heights <input type="text" id="lrh" value="2 1 5 6 2 3 1 3" size="30" oninput="lrHist()" /></label>
  <div id="lrout"></div>
  <p>The player steps through the stack for the first $16$ bars: bars on the stack are blue, the current bar orange, the rectangle of a popped bar dashed blue and the best so far red.</p>
  <div id="lrplayer"></div>
  <button onClick="lrGrid()">Random grid</button>
  <div id="lrgrid"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://leetcode.com/problems/largest-rectangle-in-histogram/">Largest Rectangle in Histogram</a> - LeetCode 84.</li>',
 '<li><a rel="external" href="https://leetcode.com/problems/maximal-rectangle/">Maximal Rectangle</a> - LeetCode 85, the grid version.</li>',
]
page('largest-rectangle/index.html', 'Largest Rectangle in a Histogram', body, 'cores/largest-rectangle.js', demo_js, demo_html, 'lrHist(); lrGrid();', further)
