import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are in a cave with many chambers. From each chamber at most two slides go down, one on the left and one on the right. You can only slide down, never up again. And you want to see all the chambers.</p>
<p>How do you get back up when you have seen the left side? Usually you would take a list with you, of all the chambers where the right side is still to come. In a deep cave this list gets long.</p>
<p>Now imagine that you may not take anything with you. No list, no pencil, only a few ropes lying around in the cave. <b>It works all the same.</b> And when you leave, everything is as it was before.</p>
<p>In a computer such a cave is called a tree, and it is one of the most common ways to keep things in order. If there is hardly any memory left, or if the tree is a million steps deep, this trick helps.</p>
<p>I like it because the way back is hidden in the cave itself.</p>

<h3 id="the-way-back-up">Five Chambers</h3>
<p>At the top is chamber 4. From there you slide left to 2 and right to 5. From 2 you slide left to 1 and right to 3. We want to visit them in order, so 1, 2, 3, 4, 5. That means for every chamber first everything on the left, then the chamber itself, then everything on the right.</p>
<p>Before you slide down on the left, think about where you will be at the very end over there. In the last chamber on the left side, and that is the one <b>furthest to the right</b>. There is no slide going on to the right there, only an empty hook. <b>Tie a rope to it that leads back up to you.</b></p>
<table class="steps words">
<thead><tr><th>you are at</th><th>what you do</th><th>visited</th></tr></thead>
<tbody>
<tr><td>4</td><td>last on the left is 3. Tie a rope from 3 to 4, slide left</td><td></td></tr>
<tr><td>2</td><td>last on the left is 1. Tie a rope from 1 to 2, slide left</td><td></td></tr>
<tr><td>1</td><td>nothing on the left. Go right, that is up the rope</td><td class="result">1</td></tr>
<tr><td>2</td><td>the rope from 1 is there already. Untie it, slide right</td><td class="result">2</td></tr>
<tr><td>3</td><td>nothing on the left. Go right, that is up the rope</td><td class="result">3</td></tr>
<tr><td>4</td><td>the rope from 3 is there already. Untie it, slide right</td><td class="result">4</td></tr>
<tr><td>5</td><td>nothing on the left and nothing on the right. Done</td><td class="result">5</td></tr>
</tbody>
</table>
<p>How do you know in chamber 2 whether you have come for the first or for the second time? Look for the rope. If there is none, everything on the left is still to come. If it is there, you have just climbed up it, and the left side is done.</p>
<img src="img/threads.svg" alt="five chambers as a tree with 4 at the top; you are at 1, which is blue; dashed orange ropes lead from 1 up to 2 and from 3 up to 4"/>
<p>In the picture you have just arrived at 1. Both ropes are hanging. In the end none of them is left.</p>

<h3 id="why-its-linear">Isn't Looking for the Last One Slow?</h3>
<p>For every chamber you look twice for the last one on the left side, once to tie the rope and once to untie it. For that you go one step to the left and then always to the right.</p>
<p>That looks like much more work. But every slide to the right belongs to only one such search, because only one chamber lies above it at the left turn. So each slide is used at most twice for searching. With a million chambers it is at most two million steps more, wherever they are.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how much memory you have, and whether you may change the tree for a moment:</p>
<ul>
<li><b>An ordinary tree and enough memory.</b> Take a list, or let the program call itself. That is shorter and easier to read.</li>
<li><b>Hardly any memory, or a tree that may be extremely deep.</b> Take this.</li>
<li><b>Each chamber knows the one above it.</b> Then you need neither a list nor ropes. You simply go up.</li>
<li><b>You only want one certain chamber.</b> Then don't go through all of them. In an ordered tree you find it on the way down.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't stop halfway.</b> If you have found what you were looking for and simply leave, ropes are still hanging there. Then the next one who comes goes round in circles for ever. Go on to the end, or untie them first.</p>
<p><b>Nobody else may be in the cave at the same time.</b> For another program the tree looks broken in between.</p>
<p><b>If you want to throw the tree away as you go,</b> be careful. Read where the slide goes before you delete the chamber.</p>
<p><b>Another order.</b> If you want to see each chamber before its left side, visit it when you tie the rope, and not when you untie it. For "last of all" it is more difficult.</p>
<p>Joseph Morris published it in 1979. In books the rope is called a thread.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>visit_all(top) {
  here <- top
  while here is a chamber {
    if here has nothing on the left {
      visit here
      here <- here.right         # a slide or a rope
    } else {
      last <- here.left
      while last.right leads on, but not to here
        last <- last.right
      if last.right is empty {   # the first time
        last.right <- here       # tie the rope
        here <- here.left
      } else {                   # back again
        last.right <- empty      # untie it
        visit here
        here <- here.right
      }
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the five chambers. Step through them. You are at the blue one, and the ropes are dashed. Then take a larger cave. How many ropes hang at the same time at most?</p>
'''
demo_js = ESC + r'''

const MO_CODE = ['begin at the top', 'nothing on the left: visit it, go right or up the rope', '  otherwise look for the last one on the left side', '    its hook is empty: tie a rope and slide left', '    the rope is there: untie it, visit, slide right', 'all visited, and no rope is left'];
let moPlayer = null, moRoot = null;
function moDraw(f) {
    const pos = new Map(); let col = 0, maxD = 0;
    const place = (t, d) => { if (!t) return; place(t.left, d + 1); pos.set(t.key, [col++, d]); maxD = Math.max(maxD, d); place(t.right, d + 1); };
    place(moRoot, 0);
    const DX = Math.min(col < 7 ? 64 : 44, 640 / Math.max(1, col)), DY = 54, X0 = 22, Y0 = 20, X = k => X0 + pos.get(k)[0] * DX, Y = k => Y0 + pos.get(k)[1] * DY;
    const W = X0 * 2 + (col - 1) * DX, H = Y0 + maxD * DY + 56;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the cave, its ropes and the chambers visited">';
    svg += '<defs><marker id="moarrow" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="darkorange"/></marker></defs>';
    const edges = t => { if (!t) return; for (const k of [t.left, t.right]) if (k) svg += '<line x1="' + X(t.key) + '" y1="' + Y(t.key) + '" x2="' + X(k.key) + '" y2="' + Y(k.key) + '" stroke="#999999"/>'; edges(t.left); edges(t.right); };
    edges(moRoot);
    f.threads.forEach(([a, b]) => { const x1 = X(a) + 12, y1 = Y(a) - 4, x2 = X(b) + 9, y2 = Y(b) + 11; svg += '<path d="M' + x1 + ',' + y1 + ' C' + (x1 + 30) + ',' + (y1 - 16) + ' ' + (x2 + 24) + ',' + (y2 + 24) + ' ' + x2 + ',' + y2 + '" fill="none" stroke="darkorange" stroke-dasharray="4,3" stroke-width="2" marker-end="url(#moarrow)"/>'; });
    pos.forEach((_, k) => {
        const col = k === f.visit || k === f.cur ? 'blue' : k === f.pred ? 'darkorange' : 'black';
        svg += '<circle cx="' + X(k) + '" cy="' + Y(k) + '" r="13" fill="' + (f.out.includes(k) ? '#dde6ff' : 'white') + '" stroke="' + col + '" stroke-width="' + (col === 'black' ? 1 : 2.5) + '"/><text x="' + X(k) + '" y="' + (Y(k) + 5) + '" text-anchor="middle" font-size="13">' + k + '</text>';
    });
    svg += '<text x="4" y="' + (H - 12) + '" font-size="13" fill="gray">visited: </text><text x="64" y="' + (H - 12) + '" font-size="14">' + f.out.join(' ') + '</text>';
    return svg + '</svg>';
}
function moRandom(n) {
    const keys = n === 5 ? [4, 2, 5, 1, 3] : [];
    while (keys.length < n) { const k = 1 + Math.floor(Math.random() * 99); if (!keys.includes(k)) keys.push(k); }
    moRoot = bstFromKeys(keys);
    if (!moPlayer) moPlayer = new Player(document.getElementById('moplayer'), { code: MO_CODE, frames: [], draw: moDraw });
    moPlayer.load(morrisSteps(moRoot));
    const st = { steps: 0 }; let h = 0; const height = (t, d) => { if (t) { h = Math.max(h, d); height(t.left, d + 1); height(t.right, d + 1); } }; height(moRoot, 1);
    morrisInorder(moRoot, () => {}, st);
    document.getElementById('monote').textContent = 'There are ' + n + ' chambers, up to ' + h + ' below each other. A list would hold up to ' + h + ' of them. Here you only have to know where you are. Looking for the last one on the left took ' + st.steps + ' steps in all.';
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <button onClick="moRandom(5)">The five chambers</button>
  <button onClick="moRandom(9)">Nine others</button>
  <button onClick="moRandom(15)">Fifteen</button>
  <div id="moplayer"></div>
  <p id="monote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0020-0190(79)90068-1">Traversing Binary Trees Simply and Cheaply</a> - Morris (1979), the original note.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Threaded_binary_tree">Threaded binary tree</a> - Wikipedia, trees that keep such links permanently.</li>',
 '<li><a href="../splay-tree/index.html">Splay Trees</a> - another tree algorithm that rewires links as it goes.</li>',
]
page('morris-traversal/index.html', 'Morris Tree Traversal', body, 'cores/morris-traversal.js', demo_js, demo_html, 'moRandom(5);', further)
