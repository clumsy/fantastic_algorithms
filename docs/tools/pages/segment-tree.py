import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Everybody in sales gets a hundred more. The boss doesn't walk past five hundred desks to say so. She tells the head of sales. He writes it on a note, and he passes it on only when somebody asks what a particular person earns.</p>
<p>A computer can do the same. You have a long row of numbers. You want to know the sum or the smallest one of any stretch. And you want to add something to a whole stretch at once. If you go through all of them each time, it is slow. With notes it takes a few steps, however long the stretch is.</p>
<p>It is needed when many things change at once. How busy is each hour of the day, when bookings come and go? Which part of the wall is still in the shade?</p>
<p>I like it because the trick is putting things off. What nobody asks about never has to be done.</p>

<h3 id="blocks-of-blocks">Eight People</h3>
<p>Eight people earn $5, 2, 7, 1, 4, 6, 3$ and $8$. Write down for each pair what they earn together, then for each four, then for all. And always the smallest as well:</p>
<table class="steps">
<thead><tr><th>people</th><th>together</th><th>the smallest</th></tr></thead>
<tbody>
<tr><td>1 to 8</td><td>36</td><td>1</td></tr>
<tr><td>1 to 4</td><td>15</td><td>1</td></tr>
<tr><td>5 to 8</td><td>21</td><td>3</td></tr>
<tr><td>1 to 2</td><td>7</td><td>2</td></tr>
<tr><td>3 to 4</td><td class="result">8</td><td class="result">1</td></tr>
<tr><td>5 to 6</td><td class="result">10</td><td class="result">4</td></tr>
<tr><td>7 to 8</td><td>11</td><td>3</td></tr>
</tbody>
</table>
<p>What do the people from $2$ to $6$ earn together? Take person $2$ alone, then the pair $3$ and $4$, then the pair $5$ and $6$. That is $2 + 8 + 10 = 20$. You needed three numbers and not five.</p>
<p>With a million people you never need more than about forty. <b>Of each size you need at most two blocks,</b> one at the left end of the stretch and one at the right. Everything between them is in larger blocks already.</p>

<h3 id="alternative-intuition">Like a Tournament</h3>
<p>For the smallest number it is like a tournament where the smaller one always goes on. All matches have been played. If you ask for the people from $2$ to $6$, nobody plays again. You only look who has won in these three parts, and compare those:</p>
<img src="img/tournament.svg" alt="the eight numbers 5, 2, 7, 1, 4, 6, 3, 8 as a tournament in which the smaller one goes up; for the people 2 to 6 the winners 2, 1 and 4 of three parts are marked in red"/>
<p>And if one person earns something else? Then only their own matches have to be played again, one in each round. With eight people that is three, with a million it is twenty.</p>

<h3 id="lazy-notes">Leave a Note</h3>
<p>Now the people from $2$ to $6$ each get $3$ more. Again it is person $2$ and two pairs. In a pair there are two people, so together they earn $6$ more, and the smallest of them $3$ more. You know that without looking at a single one.</p>
<p>So write down the new sum, and beside it a note, "plus $3$ for everybody below". Then stop:</p>
<img src="img/lazy.svg" alt="the blocks after adding 3 to the people 2 to 6: person 2 has 5, the pairs 3 to 4 and 5 to 6 have 14 and 16 and carry a red note plus 3, while the single numbers below them are still the old ones"/>
<p>Below the note the old numbers are still there, $7$ and $1$. They are wrong, but the note says by how much. The larger blocks above are added up anew, so they are right.</p>
<p>What if somebody asks now what person $3$ earns? On the way down you come past the note. <b>Pass it on one step, and only then go on.</b> Person $3$ gets $7 + 3 = 10$ and person $4$ gets $1 + 3 = 4$. The note is gone. In larger blocks the two halves get it as a note again, and nobody below them hears of it yet.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It can do a lot, but often something simpler is enough:</p>
<ul>
<li><b>Nothing changes, and you want sums.</b> Then <a href="../prefix-sums/index.html">one row of sums</a> is enough.</li>
<li><b>Single numbers change, and you want sums.</b> Take the <a href="../fenwick-tree/index.html">café's slips</a>. They are shorter and faster.</li>
<li><b>You want the smallest or the largest, or whole stretches change.</b> Take this.</li>
<li><b>You also want to insert something in the middle.</b> Then you need a tree that can grow, for example a <a href="../treap/index.html">treap</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Pass on the note before you go down.</b> If you forget it even once, somebody gets an old number. It happens both when you ask and when you change something.</p>
<p><b>The sum and the smallest change differently.</b> The sum grows by $3$ for each person in the block, the smallest only once by $3$.</p>
<p><b>Two notes on one block.</b> With "plus $3$" and then "plus $5$" it is easy, together "plus $8$". With "everybody gets exactly $10$" a later note wipes out the earlier one. Think about the order before you write anything.</p>
<p><b>Not every question works.</b> You must be able to put the answer for a block together from its two halves. For the sum, the smallest and the largest that is possible. For the most frequent number it isn't.</p>
<p>In books this is a segment tree, and the notes are lazy propagation. Jon Bentley described such trees in 1977.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>raise(block, from, to, more) {
  if block lies outside from .. to: return
  if block lies inside from .. to {
    block.sum <- block.sum + more * people in block
    block.smallest <- block.smallest + more
    block.note <- block.note + more
    return                       # that is enough
  }
  pass_on(block)
  raise(left half, from, to, more)
  raise(right half, from, to, more)
  block.sum <- left.sum + right.sum
  block.smallest <- min(left.smallest, right.smallest)
}

pass_on(block) {
  do for both halves what the note says,
    and add it to their own notes
  block.note <- 0
}

ask(block, from, to) {
  if block lies outside: nothing
  if block lies inside: its sum and its smallest
  else: pass_on(block), ask both halves,
        and put their answers together
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Sixteen people and what they earn. Add something to a stretch, and the notes appear in red. Then ask for a small stretch inside it and see how a note moves down. Blocks used as a whole are red, those that were split are blue.</p>
'''
demo_js = ESC + r'''

let stA = [], stT = null;
function stReset() {
    stA = Array.from({ length: 16 }, () => Math.floor(Math.random() * 10));
    stT = new LazySegTree(stA);
    stDraw(null, '');
}
function stRange() {
    const l = parseInt(document.getElementById('stl').value, 10), r = parseInt(document.getElementById('str').value, 10);
    return Number.isInteger(l) && Number.isInteger(r) && l >= 1 && r <= stA.length && l <= r ? [l - 1, r - 1] : null;
}
function stAdd() {
    const lr = stRange(), v = parseFloat(document.getElementById('stv').value) || 0;
    if (!lr) { stDraw(null, 'Choose a stretch between 1 and 16.'); return; }
    const seen = new Map();
    stT.add(lr[0], lr[1], v, (k, lo, hi, whole) => seen.set(k, whole));
    for (let i = lr[0]; i <= lr[1]; i++) stA[i] += v;
    stDraw(seen, 'From ' + (lr[0] + 1) + ' to ' + (lr[1] + 1) + ' everybody has ' + v + ' more. I looked at ' + stCount(seen.size, 'block') + ' and stopped at ' + [...seen.values()].filter(Boolean).length + ' of them.');
}
function stQuery() {
    const lr = stRange();
    if (!lr) { stDraw(null, 'Choose a stretch between 1 and 16.'); return; }
    const seen = new Map(), q = stT.query(lr[0], lr[1], (k, lo, hi, whole) => seen.set(k, whole));
    stDraw(seen, 'From ' + (lr[0] + 1) + ' to ' + (lr[1] + 1) + ' it is ' + q.sum + ' together, and the smallest is ' + q.min + '. That came from ' + stCount([...seen.values()].filter(Boolean).length, 'block') + '.');
}
function stCount(k, word) { return k + ' ' + word + (k === 1 ? '' : 's'); }
function stDraw(seen, msg) {
    const n = stA.length, CW = 42, LH = 46, X0 = 6, Y0 = 6, W = X0 * 2 + n * CW, levels = Math.ceil(Math.log2(n)) + 1;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (Y0 + levels * LH + 40) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the blocks and their notes">';
    const node = (k, lo, hi, d) => {
        const x1 = X0 + lo * CW + 2, x2 = X0 + (hi + 1) * CW - 2, y = Y0 + d * LH, used = seen && seen.has(k), whole = used && seen.get(k);
        svg += '<rect x="' + x1 + '" y="' + y + '" width="' + (x2 - x1) + '" height="36" fill="' + (whole ? '#ffe2d9' : used ? '#eef2ff' : 'white') + '" stroke="' + (whole ? 'red' : used ? 'blue' : '#999999') + '" stroke-width="' + (used ? 2 : 1) + '"/>';
        svg += '<text x="' + (x1 + x2) / 2 + '" y="' + (y + 16) + '" text-anchor="middle" font-size="15">' + stT.sum[k] + '</text>';
        const note = lo < hi && stT.lazy[k] ? (stT.lazy[k] > 0 ? '+' : '') + stT.lazy[k] : '';
        svg += '<text x="' + (x1 + x2) / 2 + '" y="' + (y + 31) + '" text-anchor="middle" font-size="12" fill="' + (note ? 'red' : 'gray') + '">' + (hi - lo >= 1 ? 'min ' + stT.min[k] : '') + (note ? ' ' + note : '') + '</text>';
        if (lo < hi) { const m = (lo + hi) >> 1; node(2 * k, lo, m, d + 1); node(2 * k + 1, m + 1, hi, d + 1); }
    };
    node(1, 0, n - 1, 0);
    stA.forEach((v, i) => svg += '<text x="' + (X0 + i * CW + CW / 2) + '" y="' + (Y0 + levels * LH + 14) + '" text-anchor="middle" font-size="13" fill="gray">' + (i + 1) + '</text>');
    document.getElementById('stout').innerHTML = svg + '</svg><p>' + escapeHtml(msg) + ' They earn ' + stA.join(' ') + '.</p>';
}
function stGrowth() {
    growthChart(document.getElementById('stgrowth'), { sizes: [1000, 10000, 100000],
        make: n => ({ a: Array.from({ length: n }, () => Math.floor(Math.random() * 100)), ops: Array.from({ length: n }, () => { const l = Math.floor(Math.random() * n), r = l + Math.floor(Math.random() * (n - l)); return [l, r]; }) }),
        methods: [{ name: 'with notes', run: x => { const T = new LazySegTree(x.a); let c = 0; x.ops.forEach(([l, r], k) => { if (k & 1) c += T.query(l, r).sum; else T.add(l, r, 1); }); return c; }, order: n => n * Math.log2(n) },
                  { name: 'one by one', run: x => { const a = x.a.slice(); let c = 0; x.ops.forEach(([l, r], k) => { if (k & 1) { for (let i = l; i <= r; i++) c += a[i]; } else for (let i = l; i <= r; i++) a[i] += 1; }); return c; }, order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>from <input type="number" id="stl" value="4" min="1" max="16" style="width: 3.5em;" /></label>
  <label>to <input type="number" id="str" value="12" min="1" max="16" style="width: 3.5em;" /></label>
  <label>more <input type="number" id="stv" value="5" style="width: 4em;" /></label>
  <button onClick="stAdd()">Add it to all of them</button>
  <button onClick="stQuery()">Ask for this stretch</button>
  <button onClick="stReset()">Other people</button>
  <div id="stout"></div>
  <p>The chart shows how long it takes in your browser to add to a stretch and to ask for one in turns, with notes and one by one.</p>
  <div id="stgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/data_structures/segment_tree.html">Segment Tree</a> - cp-algorithms, with lazy propagation, assignments and more summaries.</li>',
 '<li><a href="../fenwick-tree/index.html">Fenwick Trees</a> - prefix sums in a single array, without range updates of minima.</li>',
 '<li><a href="../rectangle-union/index.html">Area of a Union of Rectangles</a> - a segment tree that counts covered length.</li>',
]
page('segment-tree/index.html', 'Segment Trees with Lazy Propagation', body, 'cores/segment-tree.js', demo_js, demo_html, 'stReset(); stAdd(); stGrowth();', further)
