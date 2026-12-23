import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In an emergency room the most urgent patient goes first. New people keep
arriving. Do you sort the whole waiting room each time? You don't need to. You
only have to know who is next, and a heap keeps exactly that much order and no
more.</p>
<p>This post describes the binary heap, the usual priority queue: insert
an item and remove the smallest in $O(\log n)$, look at the smallest in
$O(1)$. It is a complete binary tree stored in a plain array, with no
pointers. J. W. J. Williams introduced it in 1964 as part of heapsort,
and Robert Floyd showed the same year that a heap can be built from $n$
items in linear time. Many posts on this site use one: to merge the
lightest trees in <a href="../huffman-coding/index.html">Huffman Coding</a>, to keep the best $k$ keys in <a href="../weighted-reservoir/index.html">Weighted Reservoir Sampling</a>, to order timers before
<a href="../timing-wheels/index.html">Hierarchical Timing Wheels</a> replace it.</p>
<p>I like
it because the whole tree structure is two lines of index arithmetic.</p>

<h3 id="the-array-layout">The Array Layout</h3>
<p>Fill a binary tree level by level, left to right, and number the
nodes in that order from $0$. The children of node $i$ are $2i + 1$ and
$2i + 2$, its parent is $\lfloor (i - 1)/2 \rfloor$, and a tree of $n$
nodes is exactly positions $0$ to $n - 1$ of an array. A <em>min-heap</em>
also keeps the <em>heap property</em>: every node is at most its
children. In $1, 4, 2, 7, 5, 6$ the children of position $1$ are at $3$ and
$4$, and $4$ is indeed below $7$ and $5$. So the smallest item is at the root, $a[0]$, though the rest
is only partly sorted. The tree has $\lfloor \log_2 n \rfloor + 1$ levels,
and both updates walk one path between the root and a leaf.</p>

<h3 id="sift-up-and-sift-down">Sift Up and Sift Down</h3>
<p>To insert, put the new item at the end of the array, the next free
leaf, and <em>sift it up</em>: while it is smaller than its parent,
swap the two. Only the path from the new leaf to the root changes, and
everything off the path still has the heap property. Here $3$ is added
to a heap of $10$ keys at index $10$, passes $5$ and $4$, and stops below
the root $1$; the arrows show the same moves in the array:</p>
<img src="img/siftup.svg" alt="a min-heap 1 4 2 7 5 6 9 8 10 12 drawn as a tree and as an array, with a new key 3 at index 10 sifting up to index 4 then index 1, below the root 1" style="display: block; width: 85%; margin: 2em auto;"/>
<p>To remove the minimum, take $a[0]$, move the last item into the root
and <em>sift it down</em>: while it is larger than its smaller child,
swap it with that child. Each level costs two comparisons, one to pick
the smaller child and one against it. Code usually moves the sifting
item once at the end instead of swapping at every level, as the demo's
code does. A max-heap is the same with the comparison reversed, and
keys can be pairs such as (priority, item).</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>Read the heap as an organisation chart in which every boss outranks their two
staff. Nothing says how the staff of different bosses compare, so the chart is far
from a full ranking, but the top is always the best. When the top leaves, the better
of the two deputies steps up, then the better of that deputy's staff takes the
empty desk, and so on down one line of the chart. Only $\log_2 n$ people move. The
empty desk left at the bottom goes to the most recently hired person, the last item
of the array, who sifts up if they outrank their new boss. Here $1$ leaves, $2$ and
then $6$ step up, and $12$ fills the gap:</p>
<img src="img/promotion.svg" alt="the heap 1, 4, 2, 7, 5, 6, 9, 8, 10, 12 drawn as a tree; the root 1 leaves, 2 moves up into its place and 6 into 2's place, and 12, the last item, takes the empty position" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="building-a-heap-in-linear-time">Building a Heap in Linear Time</h3>
<p>Inserting $n$ items one at a time costs $O(n \log n)$ in the worst
case, which happens when they arrive in decreasing order. Floyd's method
treats the unsorted array as a tree and sifts down every node that has
children, from the last one, $\lfloor n/2 \rfloor - 1$, back to the root.
Each subtree is a heap by the time its root is sifted.</p>
<p>Half of the nodes are leaves and don't move at all. A quarter can sink one
level, an eighth two levels. Only the root can sink all the way. In general, a node at height
$h$ sifts at most $h$ levels, and only about $n / 2^{h+1}$ nodes have
height $h$, so the total is at most $\sum_h h \, n / 2^{h+1} = n$ levels and
under $2n$ comparisons. On $65{,}536$ keys in decreasing order, the
demo's code made $131{,}040$ comparisons to heapify them and $917{,}522$
to push them one by one.</p>

<h3 id="what-heaps-are-used-for">What Heaps Are Used For</h3>
<ul>
<li><em>Heapsort</em>: heapify as a max-heap, then swap the root to the
end of the array and sift down the rest, $n$ times. That is
$O(n \log n)$ in the worst case with $O(1)$ extra memory, but it is not
stable, and it jumps around memory more than quicksort does.</li>
<li><em>The $k$ largest of a stream</em>: a min-heap of size $k$ holds
the best $k$ so far, and its root is the one a new item must beat,
$O(n \log k)$ in all. <a href="../weighted-reservoir/index.html">Weighted Reservoir Sampling</a> and <a href="../priority-sampling/index.html">Priority Sampling</a> do exactly this with random keys.</li>
<li><em>Repeatedly taking the smallest</em>: Huffman coding merges the
two lightest trees and inserts the result. <a href="../prufer-code/index.html">Prüfer Codes</a> repeatedly remove the smallest leaf.</li>
<li><em>Decrease-key</em>: Dijkstra's and Prim's algorithms lower the
key of an item already in the queue. An <em>indexed heap</em> keeps
each item's position in the array, so the item can be found and sifted
up in $O(\log n)$. The demo's code includes one.</li>
</ul>
<p>A binary heap cannot merge two heaps faster than rebuilding,
$O(n)$. <a href="../skew-heap/index.html">Skew Heaps</a> are a
pointer-based heap that melds in $O(\log n)$ amortised time. In <a href="../treap/index.html">Treaps</a> the same heap property holds on
random priorities while the keys form a search tree. With millions of
timers, most of them cancelled, <a href="../timing-wheels/index.html">Hierarchical Timing Wheels</a> beat a heap's $O(\log n)$ per operation.</p>
<p>The demo's code matched a sorted array on $80{,}000$ random pushes
and pops. Heapify, max-heaps, heapsort and the top $k$ were checked on
$300$ random arrays, and the indexed heap's decrease-key and remove
were checked against a map.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>push(x) {
  i <- n; n <- n + 1
  while i > 0 and x < a[parent(i)]: a[i] <- a[parent(i)]; i <- parent(i)
  a[i] <- x
}
pop() {
  top <- a[0]; n <- n - 1; x <- a[n]; i <- 0
  while 2 * i + 1 < n {
    c <- the smaller of the children 2 * i + 1 and 2 * i + 2
    if a[c] >= x: break
    a[i] <- a[c]; i <- c
  }
  a[i] <- x; return top
}
heapify(a) { for i from n/2 - 1 down to 0: sift_down(i) }
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can heapify a list, push values and pop the minimum. The red
path is the last sift, as in the figure. The list given heapifies to the
figure's heap, so pushing $3$ repeats the figure.</p>
'''
demo_js = ESC + r'''

let bhH = null, bhLast = [], bhMsg = '';
function bhNums(id) { return document.getElementById(id).value.split(/[\s,]+/).filter(Boolean).map(Number); }
function bhHeapify() {
    const a = bhNums('bha');
    if (a.some(v => !isFinite(v))) { document.getElementById('bhout').textContent = 'Numbers only.'; return; }
    if (a.length > 31) { document.getElementById('bhout').textContent = 'At most 31 numbers, five levels, so the tree fits.'; return; }
    let c = 0; bhH = new BinaryHeap((x, y) => { c++; return x < y; }, a); bhLast = [];
    bhMsg = 'Heapified ' + a.length + ' numbers with ' + c + ' comparisons, sifting down from index ' + ((a.length >> 1) - 1) + ' back to 0.';
    bhDraw();
}
function bhPush() {
    const x = bhNums('bhx')[0], out = document.getElementById('bhout');
    if (!bhH) bhHeapify();
    if (!isFinite(x)) { out.textContent = 'Push a number.'; return; }
    if (bhH.size >= 31) { bhMsg = 'The heap is full for drawing: 31 numbers.'; bhDraw(); return; }
    bhH.trace = []; bhH.push(x); bhLast = bhH.trace; bhH.trace = null;
    bhMsg = 'Pushed ' + x + ' at index ' + bhLast[0] + '; it sifted up ' + (bhLast.length - 1) + ' level' + (bhLast.length === 2 ? '' : 's') + ' to index ' + bhLast[bhLast.length - 1] + '.';
    bhDraw();
}
function bhPop() {
    if (!bhH) bhHeapify();
    if (!bhH.size) { bhMsg = 'The heap is empty.'; bhLast = []; bhDraw(); return; }
    const moved = bhH.a[bhH.size - 1];
    bhH.trace = []; const top = bhH.pop(); bhLast = bhH.trace; bhH.trace = null;
    bhMsg = 'Popped the minimum ' + top + '. ' + (bhH.size ? 'The last item ' + moved + ' moved to the root and sifted down ' + (bhLast.length - 1) + ' level' + (bhLast.length === 2 ? '' : 's') + ' to index ' + bhLast[bhLast.length - 1] + '.' : 'The heap is now empty.');
    bhDraw();
}
function bhDraw() {
    const a = bhH.a, n = a.length, on = new Set(bhLast), W = 560, C = Math.min(40, (W - 40) / Math.max(1, n));
    const pos = j => { const d = Math.floor(Math.log2(j + 1)), k = j + 1 - (1 << d); return [20 + (k + 0.5) * (W - 40) / (1 << d), 24 + d * 56]; };
    const depth = n ? Math.floor(Math.log2(n)) + 1 : 0, top = 24 + depth * 56;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (top + 50) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    for (let j = 1; j < n; j++) {
        const [x1, y1] = pos((j - 1) >> 1), [x2, y2] = pos(j), hot = on.has(j) && on.has((j - 1) >> 1);
        svg += '<line x1="' + x1 + '" y1="' + (y1 + 14) + '" x2="' + x2 + '" y2="' + (y2 - 14) + '" stroke="' + (hot ? 'red' : 'black') + '" stroke-width="' + (hot ? 2 : 1) + '"/>';
    }
    const r = n > 15 ? 11 : 14, fs = n > 15 ? 10 : 12;
    for (let j = 0; j < n; j++) {
        const [x, y] = pos(j);
        svg += '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="white" stroke="' + (on.has(j) ? 'red' : 'black') + '" stroke-width="' + (on.has(j) ? 2 : 1) + '"/><text x="' + x + '" y="' + (y + 4) + '" text-anchor="middle" font-size="' + fs + '" fill="black">' + a[j] + '</text>';
    }
    for (let j = 0; j < n; j++) {
        const X = 20 + j * C;
        svg += '<rect x="' + X + '" y="' + top + '" width="' + (C - 2) + '" height="22" fill="none" stroke="' + (on.has(j) ? 'red' : 'gray') + '" stroke-width="' + (on.has(j) ? 2 : 1) + '"/><text x="' + (X + C / 2 - 1) + '" y="' + (top + 15) + '" text-anchor="middle" font-size="' + Math.min(12, C / 2.4) + '" fill="currentColor">' + a[j] + '</text><text x="' + (X + C / 2 - 1) + '" y="' + (top + 36) + '" text-anchor="middle" font-size="8" fill="gray">' + j + '</text>';
    }
    document.getElementById('bhfig').innerHTML = svg + '</svg>';
    document.getElementById('bhout').textContent = bhMsg + ' Size ' + n + (n ? ', minimum ' + a[0] : '') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>numbers <input id="bha" size="40" value="12 4 9 7 1 6 2 8 10 5"/></label>
  <button onClick="bhHeapify()">Heapify</button><br/>
  <label>value <input id="bhx" size="4" value="3"/></label>
  <button onClick="bhPush()">Push</button>
  <button onClick="bhPop()">Pop minimum</button>
  <div id="bhfig"></div>
  <p id="bhout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/512274.3734138">Algorithm 232: Heapsort</a> - Williams (1964), the heap and heapsort.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/355588.365103">Algorithm 245: Treesort 3</a> - Floyd (1964), building the heap bottom up in linear time.</li>',
 '<li>The Art of Computer Programming, Volume 3: Sorting and Searching - Knuth (1973; second edition 1998), section 5.2.3, heapsort and priority queues.</li>',
]
page('binary-heap/index.html', 'Binary Heaps', body, 'cores/binary-heap.js', demo_js, demo_html, 'bhHeapify();', further)
