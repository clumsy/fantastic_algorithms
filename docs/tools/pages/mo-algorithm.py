import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A librarian has a hundred slips with books to fetch. If she takes them in the order in which they came in, she walks through the whole building again and again. So she sorts them by shelf first, and then she walks through it once.</p>
<p>The books stay where they are. She sorts the <em>questions</em>.</p>
<p>A program can do the same. Somebody has a long list and asks a thousand questions about parts of it. If you know all the questions beforehand, you may answer them in any order you like. With a good order, one answer is only a short walk from the next.</p>
<p>The method is named after Mo Tao, who made it popular among Chinese programmers around 2009. It is loved in programming contests, because it solves questions for which nobody knows anything clever.</p>
<p>I like it because all the cleverness is in the order, and none in the answers.</p>

<h3 id="nine-cars">Nine Cars</h3>
<p>Nine cars have passed. Their colours were red, blue, red, green, blue, yellow, green, green, red. Four people ask how many <em>different</em> colours there were in a part of the list:</p>
<table class="steps">
<thead><tr><th>question</th><th>cars</th><th>colours</th><th>answer</th></tr></thead>
<tbody>
<tr><td>A</td><td>1 to 5</td><td>r b r g b</td><td>3</td></tr>
<tr><td>B</td><td>6 to 9</td><td>y g g r</td><td>3</td></tr>
<tr><td>C</td><td>2 to 4</td><td>b r g</td><td>3</td></tr>
<tr><td>D</td><td>7 to 9</td><td>g g r</td><td>2</td></tr>
</tbody>
</table>
<p><b>You can't put two answers together.</b> The left half has $3$ colours and the right half has $3$. Both together have $4$, and not $6$. The two numbers don't tell you which colours are in both.</p>
<p><b>But you can move a window.</b> Keep a tally for each colour. If the window grows by one car, add one to its colour. If the colour was at zero, there is a new colour. If it shrinks, subtract one. If the tally falls to zero, a colour is gone. Each such step is very cheap.</p>
<p>So the work is how far the window moves. In the order A, B, C, D that is $33$ steps. In the order C, A, B, D it is only $17$.</p>

<h3 id="mos-order">The Good Order</h3>
<p>What is a good order? If you sort by the first car only, the right end of the window may jump across the whole list every time. If you sort by the last car only, the left end jumps.</p>
<p><b>So do half of each.</b> Cut the list into blocks. Take all questions that begin in the first block, sorted by their last car. Then all that begin in the second block, and so on.</p>
<p>Within a block the right end only moves forward, so it crosses the list once. The left end moves a little back and forth, but never further than the block is wide.</p>
<p><b>One more trick.</b> At the end of the first block the right end is far on the right. So in the second block go backwards, from the last car to the first. Then you don't have to walk back for nothing. Here are $40$ questions, in both orders:</p>
<img src="img/order.svg" alt="forty questions as dots, with the first car across and the last car up; on the left, in the given order, long red lines cross the whole square; on the right the blue line goes up one strip and down the next"/>
<p>The length of the line is the work. For $20{,}000$ questions about $20{,}000$ cars, the window moved $228$ million steps in the given order, and $2.4$ million in this one.</p>
<p><b>How wide should a block be?</b> Take the length of the list and divide it by the root of the number of questions. With $20{,}000$ of each that is about $141$ cars.</p>

<h3 id="blocks">Blocks With a Label</h3>
<p>Blocks are useful in another way too, and here you needn't know the questions beforehand. Suppose that you want sums, and the numbers change now and then.</p>
<p>Take $16$ numbers in four blocks of four. Write the sum of each block on a label. Now somebody asks for the sum from place $2$ to place $13$, counted from $0$. In the middle there are two whole blocks, so read their labels. At both ends there are two loose numbers. That makes $4 + 2 = 6$ things to add, and not $12$.</p>
<p>If a number changes, correct one label. For a million numbers a question takes about $3{,}000$ steps, and a change takes two.</p>
<p>A <a href="../segment-tree/index.html">segment tree</a> is faster, with about $40$ steps for each. But blocks are easier to write, and they work for labels that a tree can't join.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Ask what the questions are about:</p>
<ul>
<li><b>Sums that never change.</b> Take <a href="../prefix-sums/index.html">prefix sums</a>. One subtraction is enough.</li>
<li><b>Sums, largest or smallest numbers, with changes.</b> Take a segment tree.</li>
<li><b>How many different ones, which is the most common, how many pairs are equal</b>, and all questions are known. Take Mo's order.</li>
<li><b>The questions come one after another</b>, and each must be answered at once. Then Mo's order is useless.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>First grow, then shrink.</b> If you do it the other way round, the window can become smaller than nothing in between, and the tallies go below zero.</p>
<p><b>Remember who asked.</b> You answer in a different order. So write down the number of each question, and hand out the answers in the old order at the end.</p>
<p><b>Adding is easy, taking away may be hard.</b> For the largest number in the window you can add one at once. But if you take the largest away, which one is next? For such questions there is a version that only grows and then jumps back.</p>
<p>In books questions that are all known beforehand are called offline, and cutting into blocks is square root decomposition.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>answer_all(list, questions) {
  width <- length of list
           / sqrt(number of questions)
  sort the questions by the block of their start;
    inside a block by their end,
    upwards in blocks 0, 2, 4, downwards in 1, 3, 5
  L <- 0
  R <- -1                       # empty window
  for each question (l, r) in this order {
    while L > l: L <- L - 1, add list[L]
    while R &lt; r: R <- R + 1, add list[R]
    while L &lt; l: remove list[L], L <- L + 1
    while R > r: remove list[R], R <- R - 1
    write down the answer for this question
  }
}

add(c) {
  if tally[c] = 0: different <- different + 1
  tally[c] <- tally[c] + 1
}
remove(c) {
  tally[c] <- tally[c] - 1
  if tally[c] = 0: different <- different - 1
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Watch the window go from question to question. The line below counts its steps and says at the end how many it would have been in the given order. The chart compares this method with counting each part from the beginning.</p>
'''
demo_js = ESC + r'''

const MO_CODE = ['put the questions in order: by the block of the left end, then by the right end', 'move the window to the next question, one step at a time', 'read off how many different ones there are'];
let moPlayer = null, moA = [], moQ = [];
function moDraw(f) {
    const n = moA.length, W = 480, C = 440 / n, X = i => 20 + i * C;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (70 + moQ.length * 9) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the array, the window and the queries">';
    if (f.L <= f.R) svg += '<rect x="' + X(f.L) + '" y="8" width="' + (f.R - f.L + 1) * C + '" height="24" fill="#dde6ff" stroke="blue" stroke-width="1.5"/>';
    moA.forEach((v, i) => svg += '<text x="' + (X(i) + C / 2) + '" y="25" text-anchor="middle" font-size="' + Math.min(12, C) + '">' + v + '</text>');
    f.order.forEach((qi, k) => {
        const [l, r] = moQ[qi], y = 48 + k * 9, done = k < f.k, cur = k === f.k;
        svg += '<line x1="' + X(l) + '" y1="' + y + '" x2="' + X(r + 1) + '" y2="' + y + '" stroke="' + (cur ? 'red' : done ? 'gray' : '#999999') + '" stroke-width="' + (cur ? 3 : 2) + '"' + (done || cur ? '' : ' stroke-opacity="0.35"') + '/>';
        if (done || cur) svg += '<text x="' + (X(r + 1) + 4) + '" y="' + (y + 3) + '" font-size="8" fill="gray">' + f.ans[qi] + '</text>';
    });
    return svg + '</svg>';
}
function moRun() {
    const n = 32;
    moA = Array.from({ length: n }, () => Math.floor(Math.random() * 6));
    moQ = Array.from({ length: 14 }, () => { const l = Math.floor(Math.random() * n); return [l, l + Math.floor(Math.random() * (n - l))]; });
    const order = moOrder(moQ, n), frames = [{ line: 0, L: 0, R: -1, k: -1, order, ans: [], note: moQ.length + ' questions, sorted by the block of their start, then by their end' }], ans = [];
    let L = 0, R = -1, steps = 0;
    distinctInRanges(moA, moQ, s => {
        const k = order.indexOf(s.qi); ans[s.qi] = s.distinct;
        frames.push({ line: 1, L, R, k, order, ans: ans.slice(), note: 'move the window from [' + L + ', ' + R + '] to [' + s.l + ', ' + s.r + ']: ' + (s.moves - steps) + ' steps' });
        steps = s.moves; L = s.l; R = s.r;
        frames.push({ line: 2, L, R, k, order, ans: ans.slice(), note: 'from ' + s.l + ' to ' + s.r + ' there ' + (s.distinct === 1 ? 'is 1 value' : 'are ' + s.distinct + ' different values') + '; ' + steps + ' steps so far' });
    });
    let naive = 0, l0 = 0, r0 = -1; moQ.forEach(([l, r]) => { naive += Math.abs(l - l0) + Math.abs(r - r0); l0 = l; r0 = r; });
    frames[frames.length - 1].note += '; in the given order it would be ' + naive;
    if (!moPlayer) moPlayer = new Player(document.getElementById('moplayer'), { code: MO_CODE, frames: [], draw: moDraw });
    moPlayer.load(frames);
    moPlayer.go(1e9);
}
function moGrowth() {
    growthChart(document.getElementById('mogrowth'), { sizes: [2000, 8000, 32000],
        make: n => ({ a: Array.from({ length: n }, () => Math.floor(Math.random() * 1000)), Q: Array.from({ length: n }, () => { const l = Math.floor(Math.random() * n); return [l, l + Math.floor(Math.random() * (n - l))]; }) }),
        methods: [{ name: "Mo's algorithm", run: d => distinctInRanges(d.a, d.Q).ans.reduce((s, x) => s + x, 0), order: n => n * Math.sqrt(n) },
                  { name: 'a set per range', run: d => d.Q.reduce((s, [l, r]) => { const seen = new Set(); for (let i = l; i <= r; i++) seen.add(d.a[i]); return s + seen.size; }, 0), order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <button onClick="moRun()">New list and questions</button>
  <div id="moplayer"></div>
  <div id="mogrowth"></div>
</div>'''
further = [
 '<li><a href="../sliding-window/index.html">Sliding Windows with k Distinct Values</a> - one window with two pointers, when the queries come in order anyway.</li>',
]
page('mo-algorithm/index.html', "Mo's Algorithm and Square Root Decomposition", body, 'cores/mo-algorithm.js', demo_js, demo_html, 'moRun(); moGrowth();', further)
