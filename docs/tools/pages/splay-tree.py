import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC, DOCS
import re


def native(name):                 # draw both trees at the same scale: use the SVG's own width
    return float(re.search(r'width="([\d.]+)pt"', open(os.path.join(DOCS, "splay-tree", "img", f"{name}.svg")).read()).group(1))


def pair(a, b, alt_a, alt_b):
    return ('<div style="display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: 1em 3em; margin: 2em auto;">'
            f'<img src="img/{a}.svg" alt="{alt_a}" style="width: {native(a):.0f}pt;"/><span>→</span>'
            f'<img src="img/{b}.svg" alt="{alt_b}" style="width: {native(b):.0f}pt;"/></div>')
body = r'''
<h3 id="introduction">Introduction</h3>
<p>On my desk is a pile of papers. Whenever I need one, I pull it out and put it back on top. Nobody ever tidies this pile. And still the papers that I use a lot are always near the top.</p>
<p>A search tree can do the same. Normally it needs about ten steps to find something among a thousand things, even if you ask for the same four all day long. This tree gets the four down to two or three steps. Nobody tells it which ones are popular, and it doesn't count either.</p>
<p>It has just one rule. <b>Whatever you touch moves to the top.</b></p>
<p>That is good for everything where a few things are wanted again and again. The last calls on your phone are an example, or the pages that everybody is reading today.</p>
<p>I like it because it gets tidier while you use it.</p>

<h3 id="splaying">Seven Numbers in a Chain</h3>
<p>In a search tree, smaller numbers are on the left and larger ones on the right. So you always know which way to go. But if things go badly, the tree is only a long chain. Here are the numbers from $1$ to $7$, with the $7$ at the top. To get to the $1$ you need six steps:</p>
<img src="img/fold.svg" alt="left a chain from 7 at the top down to 1 at the bottom; right the same numbers after asking for 1, with 1 at the top, 6 below it, and 4, 7, 2, 5 and 3 further down"/>
<p>On the right you see the tree after that question. The $1$ is at the top now. But look at the others too. None of them needs more than four steps any more, and the chain has been folded.</p>
<p>How does it do that? The simple way would be to pull the $1$ up step by step. In each step it changes places with the one above it. Then the $1$ is at the top, but all the others still hang in a long chain. If you pull it up <em>two</em> steps at a time, the chain folds. This is how many steps you need to each number:</p>
<table class="steps">
<thead><tr><th>number</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th></tr></thead>
<tbody>
<tr><td>before</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td><td>0</td></tr>
<tr><td>one at a time</td><td>0</td><td>6</td><td>5</td><td>4</td><td>3</td><td>2</td><td>1</td></tr>
<tr><td>two at a time</td><td class="result">0</td><td class="result">3</td><td class="result">4</td><td class="result">2</td><td class="result">3</td><td class="result">1</td><td class="result">2</td></tr>
</tbody>
</table>

<h3 id="two-steps">Two Steps at a Time</h3>
<p>Call the number that goes up $x$, the one above it $y$, and the one above that $z$. If all three lie in one line, $y$ first goes over $z$, and then $x$ over $y$. The boxes stand for everything that hangs below:</p>
<div style="display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: 1em 3em; margin: 2em auto;"><img src="img/zigzig-before.svg" alt="x, a left child of y, a left child of z" style="width: 130pt;"/><span>→</span><img src="img/zigzig-after.svg" alt="x at the top with y and z down its right side" style="width: 130pt;"/></div>
<p>If there is a bend, $x$ goes up between the two. They hang to its left and right afterwards:</p>
<div style="display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: 1em 3em; margin: 2em auto;"><img src="img/zigzag-before.svg" alt="x, a right child of y, a left child of z" style="width: 130pt;"/><span>→</span><img src="img/zigzag-after.svg" alt="x at the top with children y and z" style="width: 130pt;"/></div>
<p>From left to right the order stays $A, B, C, D$ in all four pictures. So it is still a search tree. If only one step is left at the end, $x$ changes places with the top.</p>

<h3 id="why-it-works">What a Slow Question Is Good For</h3>
<p>I built the worst chain there is, with the numbers from $1$ to $1023$. Then I asked for $1$, $2$, $3$ and so on. How many steps did each question take?</p>
<table class="steps">
<thead><tr><th>question</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th></tr></thead>
<tbody>
<tr><td>steps</td><td>1022</td><td>511</td><td>257</td><td>129</td><td>66</td><td>33</td><td class="result">21</td></tr>
</tbody>
</table>
<p>The first question is terribly slow. But it folds the chain in half, and the next one does it again. After a few questions the tree is in order. <b>Whoever has to walk far also clears up a lot.</b></p>
<p>That can be proved. A single question may take long, but on average each takes no more than about as many steps as in a tidy tree. For $1023$ random questions I measured $11.6$ steps each. And if I ask for the same four numbers in turn, it is $2.5$.</p>

<h3 id="operations">Adding and Taking Away</h3>
<p>Both begin with a question. To add $35$, ask for $35$. It isn't there, but its neighbour comes to the top. Then you cut the tree there, and $35$ becomes the new top.</p>
<p>To take $35$ away, ask for it, so that it is at the top. Take it off. Now you have two trees. In the left one you bring the largest number to the top. Nothing hangs on its right side, so the other tree fits there.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what people ask for:</p>
<ul>
<li><b>A few things are wanted much more often than the rest,</b> and it changes from day to day. Take this.</li>
<li><b>Every single question has to be quick.</b> Then a slow one now and then is a problem. See <a href="../avl-tree/index.html">the tree that is always balanced</a>.</li>
<li><b>You know beforehand how often each is wanted.</b> Then you can work out <a href="../optimal-bst/index.html">the best tree</a> once and leave it.</li>
<li><b>You never need the order,</b> only whether something is there. Then a table is quicker than any tree. See <a href="../cuckoo-hashing/index.html">two nests</a>.</li>
<li><b>You want to cut trees and join them.</b> It is good at that. <a href="../link-cut-tree/index.html">Another post</a> is built on it.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Even a question changes the tree.</b> If several people read at the same time, they get in each other's way. Each has to wait until the other is done.</p>
<p><b>Also bring up what you didn't find.</b> If you ask for something that isn't there, the last one on the way goes to the top. Otherwise somebody could ask for the same missing thing again and again, and it would be slow every time.</p>
<p><b>Don't take one step at a time.</b> It looks simpler, and the right one gets to the top. But the chain stays a chain, and all the good is lost.</p>
<p><b>A lot is written.</b> Every question changes several nodes. If the tree lies on a disk, that is expensive.</p>
<p>Daniel Sleator and Robert Tarjan found it in 1985. In books the moves are called zig-zig and zig-zag. Whether it is as good as any search tree can be is still open today.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>ask(tree, key) {          # returns the new top
  t <- top of the tree
  if t is empty or t has the key: return t
  if key &lt; t.key {
    if t.left is empty: return t
    if key &lt; t.left.key {            # all in one line
      t.left.left <- ask(t.left.left, key)
      t <- the left one goes over t
    } else if key > t.left.key {      # a bend
      t.left.right <- ask(t.left.right, key)
      if it isn't empty
        it goes over t.left
    }
    if t.left isn't empty: it goes over t
    return the new top
  }
  # and the same the other way round if key > t.key
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Ask for a number, and it moves to the top. Ask for it once more. Then take the chain from $1$ to $31$ and ask for $1$, then $2$, then $3$. How many steps does each one take?</p>
'''
demo_js = ESC + r'''

let sp, spLast = null, spMsg = '';
function spReset() { sp = new SplayTree(); [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45].forEach(k => sp.insert(k)); sp.rotations = 0; spLast = null; spMsg = 'A tree with 11 numbers'; spRender(0); }
function spAct(op) {
    const k = parseInt(document.getElementById('spkey').value, 10), r0 = sp.rotations;
    if (op === 'seq') { sp = new SplayTree(); for (let i = 1; i <= 31; i++) sp.insert(i); spLast = 31; spMsg = 'All numbers hang in one chain'; spRender(sp.rotations); return; }
    if (!Number.isFinite(k)) return;
    if (op === 'find') spMsg = sp.has(k) ? k + ' is at the top now' : k + ' isn’t there' + (sp.root ? ', and the search ended at ' + sp.root.key : '');
    else if (op === 'ins') spMsg = sp.insert(k) ? k + ' is new' : k + ' was there already';
    else spMsg = sp.delete(k) ? k + ' is gone' : k + ' isn’t there';
    spLast = sp.root ? sp.root.key : null;
    spRender(sp.rotations - r0);
}
function spRender(rot) {
    const nodes = [], edges = []; let x = 0, H = 0;
    const walk = (t, d) => { if (!t) return null; H = Math.max(H, d); const l = walk(t.left, d + 1); const me = { t, x: x++, d }; nodes.push(me); const r = walk(t.right, d + 1); if (l) edges.push([me, l]); if (r) edges.push([me, r]); return me; };
    walk(sp.root, 0);
    const W = 660, dx = Math.min(40, (W - 20) / Math.max(1, x)), dy = Math.min(40, 600 / Math.max(1, H)), R = Math.min(14, dx * 0.45, dy * 0.4);
    const px = m => 10 + m.x * dx + dx / 2, py = m => 20 + m.d * dy;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (40 + H * dy) + '" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    edges.forEach(([a, b]) => svg += '<line x1="' + px(a) + '" y1="' + py(a) + '" x2="' + px(b) + '" y2="' + py(b) + '" stroke="black"/>');
    nodes.forEach(m => { const hl = m.t.key === spLast, c = hl ? 'red' : 'black';
        svg += '<circle cx="' + px(m) + '" cy="' + py(m) + '" r="' + R + '" fill="white" stroke="' + c + '" stroke-width="' + (hl ? 2 : 1) + '"/><text x="' + px(m) + '" y="' + (py(m) + 4) + '" text-anchor="middle" font-size="' + Math.max(7, R * 0.8) + '" fill="' + c + '">' + m.t.key + '</text>'; });
    document.getElementById('sp').innerHTML = svg + '</svg><p>' + escapeHtml(spMsg) + '. ' + (spLast === null || rot === 0 ? '' : 'That took ' + rot + ' step' + (rot === 1 ? '' : 's') + '. ') + 'The last of the ' + x + ' numbers is ' + H + ' steps below the top.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>number <input type="number" id="spkey" value="35" style="width: 5em;" /></label>
  <button onClick="spAct('find')">Ask</button>
  <button onClick="spAct('ins')">Add</button>
  <button onClick="spAct('del')">Take away</button>
  <button onClick="spAct('seq')">Chain from 1 to 31</button>
  <button onClick="spReset()">Start again</button>
  <div id="sp"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/3828.3835">Self-Adjusting Binary Search Trees</a> - Sleator and Tarjan (1985), the original paper with the access lemma and the static optimality theorem.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Splay_tree">Splay tree</a> - Wikipedia, including the dynamic optimality conjecture, still open.</li>',
]
page('splay-tree/index.html', 'Splay Trees', body, 'cores/splay-tree.js', demo_js, demo_html, 'spReset();', further)
