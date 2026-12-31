import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You walk along a row of fruit trees with two baskets. Each basket takes only one kind of fruit. You may begin at any tree, and from there on you have to pick from every one. When you come to a third kind, you have to stop. Where do you begin, so that you get to as many trees as possible?</p>
<p>You could try every tree as a beginning. With a thousand trees that makes a thousand walks. But you would walk past the same trees again and again.</p>
<p>It can be done in <b>a single walk</b>. For that you need two people, one in front and one behind. The one in front takes trees in, and the one behind lets them go. Neither of them ever turns round.</p>
<p>Many questions about a row are of this kind. What is the longest piece of a text without any letter twice? In which hour did the most people come? What is the shortest stretch in which everything that is needed turns up?</p>
<p>I like it because you see at once that it is quick. Two people walk along a row once, and that is all.</p>

<h3 id="two-pointers">Eleven Trees</h3>
<p>There are apples, pears and cherries. In the row stand A A P A P C P P C C A. The one in front goes on as long as there are at most two kinds between them. When a third one comes, the one behind follows <b>until one kind is completely gone</b>:</p>
<table class="steps words">
<thead><tr><th>what happens</th><th>trees between them</th><th>how many</th></tr></thead>
<tbody>
<tr><td>in front as far as possible</td><td>A A P A P</td><td>5</td></tr>
<tr><td>cherries come, let go until no apple is left</td><td>P</td><td></td></tr>
<tr><td>in front as far as possible</td><td>P C P P C C</td><td class="result">6</td></tr>
<tr><td>an apple comes, let go until no pear is left</td><td>C C</td><td></td></tr>
<tr><td>in front to the end</td><td>C C A</td><td>3</td></tr>
</tbody>
</table>
<p>So begin at the fifth tree, and you get to six:</p>
<img src="img/windows.svg" alt="the row of eleven trees, and below it three bars for the longest stretches with two kinds; the one in the middle from the fifth to the tenth tree is orange"/>
<p>How do you know that a kind is gone? Keep a tally for each kind of how many trees with it are between the two. If a tree comes in, one more, and if it goes, one less. At zero the kind is gone.</p>

<h3 id="why-each-window-is-found">Do You Miss Anything?</h3>
<p>No. Each of these stretches can't get any longer, neither at the front nor at the back. In front the third kind would come. And behind it stands a tree of the kind that has just gone completely.</p>
<p>So when the one behind has let go of just as much as necessary, he stands at the beginning of the next stretch. And the one in front goes as far as it reaches. You don't miss a single one.</p>
<p>And it is quick. The one in front takes each tree in once, and the one behind lets each go at most once. With a thousand trees that is at most two thousand steps, no matter how many stretches there are.</p>

<h3 id="how-many">How Many Are There?</h3>
<p>Sometimes you don't want the longest but want to know <em>how many</em> stretches have exactly two kinds. There is a nice trick for that. Count those with at most two kinds, and take away those with at most one.</p>
<p>"At most" is easy to count. Stand with the one in front at any tree, and let the one behind follow until it fits. Then every tree between them is a possible beginning. So add how many there are.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what changes when a tree comes in or goes:</p>
<ul>
<li><b>If a longer stretch is too much, it doesn't get better by growing.</b> Then take this. Kinds of fruit are like that, and so are sums of numbers above zero.</li>
<li><b>There are negative numbers too.</b> Then a longer stretch may have a smaller sum, and the two don't know what to do. Take <a href="../prefix-sums/index.html">sums from the start</a>.</li>
<li><b>The largest number in the last ten.</b> There the length is fixed, and you need a <a href="../monotonic-queue/index.html">queue with two ends</a>.</li>
<li><b>Many questions about any stretches.</b> Then see <a href="../mo-algorithm/index.html">put the questions in a good order</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Let go until the kind is really gone.</b> One tree less isn't enough if there are more of the same kind.</p>
<p><b>Does it say "at most" or "exactly"?</b> With "at most two" a stretch with a single kind counts as well.</p>
<p><b>The end of the row.</b> The last stretch ends there, not because a third kind comes. Don't forget it.</p>
<p><b>The one behind never overtakes.</b> If the two stand at the same tree, nothing is between them. That is allowed.</p>
<p>In books this is called two pointers or a sliding window. It is one of the most common questions in job interviews.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>longest_stretches(trees, k) {        # k baskets
  behind <- 1
  front <- 1                         # the next tree
  count[kind] <- 0 for each kind
  while front is a tree {
    while there are k kinds between them {
      let go of trees[behind]:  count one less
      behind <- behind + 1
    }
    while front is a tree and it has room {
      take in trees[front]:  count one more
      front <- front + 1
    }
    say "from behind to front - 1"
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the eleven trees. Step through it, or let it play. The blue line is the one behind, and the orange one is in front. Then take three baskets. How far do you get now? You can also type in letters of your own.</p>
'''
demo_js = ESC + r'''

const SW_CODE = ['as long as there are trees ahead', '  behind: let go until one kind is gone', '  in front: take in as long as there is a basket', '  as long as possible: write the stretch down', 'both have walked along the row once'];
let swPlayer = null;
function swDraw(f) {
    const x = swPlayer.x, CW = Math.min(30, 680 / Math.max(1, x.length)), X0 = 6, W = X0 * 2 + x.length * CW, rows = f.found.length;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (70 + rows * 16) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the row of trees and the two people">';
    [...x].forEach((c, p) => {
        const inside = p >= f.i && p < f.j;
        svg += '<rect x="' + (X0 + p * CW) + '" y="16" width="' + CW + '" height="28" fill="' + (inside ? '#dde6ff' : 'white') + '" stroke="black"/><text x="' + (X0 + p * CW + CW / 2) + '" y="36" text-anchor="middle" font-size="15">' + escapeHtml(c) + '</text>';
        svg += '<text x="' + (X0 + p * CW + CW / 2) + '" y="11" text-anchor="middle" font-size="10" fill="gray">' + (p + 1) + '</text>';
    });
    svg += '<line x1="' + (X0 + f.i * CW) + '" y1="12" x2="' + (X0 + f.i * CW) + '" y2="48" stroke="blue" stroke-width="3"/><line x1="' + (X0 + f.j * CW) + '" y1="12" x2="' + (X0 + f.j * CW) + '" y2="48" stroke="darkorange" stroke-width="3"/>';
    f.found.forEach(([a, b], r) => svg += '<rect x="' + (X0 + a * CW + 2) + '" y="' + (56 + r * 16) + '" width="' + ((b - a) * CW - 4) + '" height="10" fill="#eef2ff" stroke="blue"/>');
    return svg + '</svg>';
}
function swRun() {
    const x = [...document.getElementById('swx').value.slice(0, 40)], k = Math.max(1, parseInt(document.getElementById('swk').value, 10) || 1), out = document.getElementById('swout');
    if (!x.length) { out.textContent = 'Type in some letters.'; return; }
    const trace = [], found = windowsKDistinct(x, k, trace), frames = [{ line: 0, i: 0, j: 0, found: [], note: 'Both stand at the first tree, and nothing is between them.' }], got = [];
    trace.forEach(t => {
        if (t.op === 'report') got.push([t.i, t.j]);
        frames.push({ line: t.op === 'shrink' ? 1 : t.op === 'grow' ? 2 : 3, i: t.i, j: t.j, found: got.slice(),
            note: t.op === 'report' ? 'It can’t get any longer. From tree ' + (t.i + 1) + ' to ' + t.j + ' that makes ' + (t.j - t.i) + '.' : (t.op === 'grow' ? x[t.j - 1] + ' comes in.' : x[t.i - 1] + ' goes.') + ' Now there ' + (t.dist === 1 ? 'is 1 kind' : 'are ' + t.dist + ' kinds') + ' between them.' });
    });
    frames.push({ line: 4, i: frames[frames.length - 1].i, j: x.length, found: got.slice(), note: (found.length === 1 ? 'One stretch was found' : found.length + ' stretches were found') + ' in ' + trace.filter(t => t.op !== 'report').length + ' steps, for ' + x.length + ' trees.' });
    if (!swPlayer) swPlayer = new Player(document.getElementById('swplayer'), { code: SW_CODE, frames: [], draw: swDraw });
    swPlayer.x = x;                                  // read by swDraw
    swPlayer.load(frames);
    const [a, b] = longestAtMostK(x, k);
    out.textContent = 'The longest stretch goes from tree ' + (a + 1) + ' to ' + b + ', ' + x.slice(a, b).join('') + '. If you count all stretches with exactly ' + (k === 1 ? 'one kind' : k + ' kinds') + ', the short ones too, there are ' + countExactlyK(x, k) + '.';
}
function swGrowth() {
    growthChart(document.getElementById('swgrowth'), { sizes: [1000, 10000, 100000],
        make: n => Array.from({ length: n }, () => Math.floor(Math.random() * 5)),
        methods: [{ name: 'one walk', run: x => countExactlyK(x, 5), order: n => n },
                  { name: 'begin at every tree', run: x => { let c = 0; for (let i = 0; i < x.length; i++) { const seen = new Set(); for (let j = i; j < x.length; j++) { seen.add(x[j]); if (seen.size === 5) c++; else if (seen.size > 5) break; } } return c; }, order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <label>trees <input type="text" id="swx" value="AAPAPCPPCCA" size="24" oninput="swRun()" /></label>
  <label>baskets <input type="number" id="swk" value="2" min="1" style="width: 3.5em;" oninput="swRun()" /></label>
  <div id="swplayer"></div>
  <p id="swout"></p>
  <p>Here there are five baskets and only five kinds of fruit. Whoever begins at every tree then has to walk to the end each time. That is the hardest case for it.</p>
  <div id="swgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1017/9781108591928">Competitive Programming in Python: 128 Algorithms to Develop your Coding Skills</a> - Dürr and Vie (2020), where the largest-windows problem comes from.</li>',
 '<li><a rel="external" href="https://leetcode.com/problems/subarrays-with-k-different-integers/">Subarrays with K Different Integers</a> - LeetCode 992, the counting version.</li>',
 '<li><a href="../majority-vote/index.html">Majority Vote and Misra-Gries</a> - another one-pass scan with counters.</li>',
]
page('sliding-window/index.html', 'Sliding Windows with k Distinct Values', body, 'cores/sliding-window.js', demo_js, demo_html, 'swRun(); swGrowth();', further)
