import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are writing a novel. At the very beginning you put in one more letter. In the computer the text lies in a long row, letter by letter. So all the letters behind it have to move up by one place, perhaps a million of them. And that at every stroke of a key.</p>
<p>Wouldn't it be better to <b>cut the row there and put a new piece in between</b>? For that you must not have one long row but many short pieces. And you need something that tells you which piece comes when.</p>
<p>Some text editors do that, and some programming languages store long texts in this way without your noticing.</p>
<p>As a present you get "undo" for nothing. The old text is still there after every change.</p>
<p>I like it because one small number at each fork is enough to make a text out of loose pieces.</p>

<h3 id="the-tree">Hello, My Name Is Simon</h3>
<p>That is 22 letters, if you count the gaps as well. Here each gap is written as a _. We cut the text into four pieces and put signposts above them. On each signpost stands only <b>how many letters are on its left</b>:</p>
<img src="img/tree.svg" alt="a tree with the signpost 11 at the top and two signposts 5 below it; at the bottom are the pieces Hello, _my_na, me_is and _Simon; the way to the thirteenth letter goes right and then left and is orange"/>
<p>Where is the 13th letter? Begin at the top:</p>
<table class="steps words">
<thead><tr><th>signpost</th><th>you look for</th><th>so</th></tr></thead>
<tbody>
<tr><td>11</td><td>13</td><td>more than 11, go right. There it is number 13 − 11 = 2</td></tr>
<tr><td>5</td><td>2</td><td>not more than 5, go left</td></tr>
<tr><td>me_is</td><td>2</td><td class="result">the second letter is an e</td></tr>
</tbody>
</table>
<p>If you go right, you have passed everything on the left. So take it away. That is all there is to it. With a million letters you pass about seventeen signposts.</p>

<h3 id="split-and-concat">Put Something In</h3>
<p>It should be "Hello, my <em>full</em> name is Simon". So "full_" has to go in after the 9th letter. For that you need only two moves:</p>
<ul>
<li><b>Cut.</b> Go to the 9th letter as before, and cut the piece there in two. "_my_na" becomes "_my_" and "na".</li>
<li><b>Join.</b> Take two texts, and put a new signpost above them. On it write how long the left one is.</li>
</ul>
<p>So cut once and join twice, first the left part with "full_" and then that with the rest:</p>
<img src="img/insert.svg" alt="the tree after the change; the pieces are now Hello, _my_, full_, na, me_is and _Simon; four signposts are new and blue"/>
<p>Only the signposts on the way are new. The pieces "Hello", "me_is" and "_Simon" haven't been touched. Even if there were a million letters behind them, it would be just as quick.</p>
<p>Taking something out goes in the same way. Cut twice, leave out the middle and join the two ends.</p>

<h3 id="undo">Going Back Costs Nothing</h3>
<p>Never change an old signpost, always put up a new one. Then the old text is still there. Its top signpost still points to the old pieces, and the new one uses most of them too. So for "undo" you only have to remember the old one at the top.</p>

<h3 id="balance">When It Leans to One Side</h3>
<p>If you always put something at the end, each time there is one more signpost on top. After four thousand letters you would have to pass four thousand of them. Then nothing has been gained.</p>
<p>So look now and then how high it has become. If it is too high for its length, build it anew from all the pieces, nicely in halves. That takes a moment, but it is needed only rarely. In the demo there are only ten signposts one above the other after four thousand single letters.</p>
<p>It also helps to put two very short pieces together straight away.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you do with the text:</p>
<ul>
<li><b>A very long text that is changed in many places.</b> Take this.</li>
<li><b>A text that is mostly read.</b> Then keep it in one row. Nothing is quicker to read.</li>
<li><b>You write at one place for a while, and then at another.</b> For that many editors have a simpler trick. They leave a gap at the place where you are writing, and move it along.</li>
<li><b>Only add something at the end, many times.</b> Then collect the pieces in a list and join them all at once at the end.</li>
<li><b>Not letters but numbers, with sums over a stretch.</b> Then see the <a href="../treap/index.html">treap</a>. It can be cut and joined in the same way.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Pieces that are too short.</b> If each letter is a piece of its own, the signposts take up more room than the text. Some hundred letters for each is a good size.</p>
<p><b>Reading letter by letter from the top</b> is slow. If you want everything, go through the pieces from left to right.</p>
<p><b>Which signposts change?</b> If something is put in on the left, all signposts above it have to count more. On the right nothing changes.</p>
<p><b>For short texts it isn't worth it.</b> A computer moves a thousand letters in less time than it takes to go down a tree.</p>
<p>Hans Boehm, Russ Atkinson and Michael Plass described it in 1995. They called it a rope, because it is twisted together from many strings.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>letter(text, i) {             # the first is 1
  if text is a single piece: return its i-th letter
  if i &lt;= text.left_length
    return letter(text.left, i)
  return letter(text.right, i - text.left_length)
}

join(a, b) = new signpost, left a, right b,
             with the length of a on it

cut(text, i) {                # after i letters
  if text is a single piece: cut it
  if i &lt;= text.left_length {
    a, b <- cut(text.left, i)
    return a and join(b, text.right)
  }
  a, b <- cut(text.right, i - text.left_length)
  return join(text.left, a) and b
}

put_in(text, i, new) {
  a, b <- cut(text, i)
  return join(join(a, new), b)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the text from above. Put "full_" in after the 9th letter, and see which signposts there are now. Then take five letters out. The fourth button adds a thousand single letters at the end. How high does the tree get?</p>
'''
demo_js = ESC + r'''

let rope = Rope.from('Hello_my_name_is_Simon'), ropeMsg = 'This is the text from above';
function num(id) { return parseInt(document.getElementById(id).value, 10) || 0; }
function ropeAct(op) {
    const n = rope.length;
    if (op === 'ins') { const i = Math.max(0, Math.min(n, num('pos'))), s = document.getElementById('txt').value; rope = rope.insert(i, s); ropeMsg = '"' + s + '" now stands behind letter ' + i; }
    else if (op === 'del') { const i = Math.max(0, Math.min(n, num('pos'))), j = Math.max(i, Math.min(n, i + num('cnt'))); rope = rope.remove(i, j); ropeMsg = (j - i === 1 ? 'One letter has' : (j - i) + ' letters have') + ' been taken out behind letter ' + i; }
    else if (op === 'app') { for (let k = 0; k < 1000; k++) rope = rope.insert(rope.length, 'x'); ropeMsg = 'A thousand single letters have been added at the end'; }
    else { rope = Rope.from('Hello_my_name_is_Simon'); ropeMsg = 'This is the text from above'; }
    ropeRender();
}
function ropeRender() {
    const nodes = [], edges = []; let x = 0;
    const walk = (t, d) => {
        if (t.text !== null) { const me = { t, x: x++, d }; nodes.push(me); return me; }
        const l = walk(t.left, d + 1), r = walk(t.right, d + 1), me = { t, x: (l.x + r.x) / 2, d };
        nodes.push(me); edges.push([me, l], [me, r]); return me;
    };
    const out = document.getElementById('rope');
    const info = '<p>' + escapeHtml(ropeMsg) + '. It has ' + rope.length.toLocaleString() + ' letters in ' + rope.leaves().length + ' pieces, and at most ' + rope.depth + ' signposts are one above the other.</p>';
    if (rope.length > 400) { out.innerHTML = info + '<p>It is too large to be drawn.</p>'; return; }
    walk(rope, 0);
    const leaves = x, W = 660, dx = Math.min(72, (W - 20) / Math.max(1, leaves)), dy = 44;
    const px = m => 10 + m.x * dx + dx / 2, py = m => 20 + m.d * dy, fs = Math.min(12, dx / 6);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (40 + rope.depth * dy) + '" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    edges.forEach(([a, b]) => svg += '<line x1="' + px(a) + '" y1="' + py(a) + '" x2="' + px(b) + '" y2="' + py(b) + '" stroke="black"/>');
    nodes.forEach(m => {
        if (m.t.text !== null) svg += '<rect x="' + (px(m) - dx * 0.46) + '" y="' + (py(m) - 10) + '" width="' + dx * 0.92 + '" height="20" rx="5" fill="white" stroke="black"/><text x="' + px(m) + '" y="' + (py(m) + 4) + '" text-anchor="middle" font-size="' + fs + '">' + escapeHtml(m.t.text) + '</text>';
        else svg += '<circle cx="' + px(m) + '" cy="' + py(m) + '" r="13" fill="white" stroke="black"/><text x="' + px(m) + '" y="' + (py(m) + 4) + '" text-anchor="middle" font-size="12">' + m.t.weight + '</text>';
    });
    out.innerHTML = svg + '</svg>' + info + '<p style="font-family: monospace; word-break: break-all;">' + escapeHtml(rope.toString()) + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>behind letter <input type="number" id="pos" value="9" style="width: 5em;" /></label>
  <label>text <input type="text" id="txt" value="full_" size="10" /></label>
  <button onClick="ropeAct('ins')">Put in</button>
  <label>how many <input type="number" id="cnt" value="5" style="width: 4em;" /></label>
  <button onClick="ropeAct('del')">Take out</button>
  <button onClick="ropeAct('app')">Add 1,000 letters</button>
  <button onClick="ropeAct('reset')">Start again</button>
  <div id="rope"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1002/spe.4380251203">Ropes: An Alternative to Strings</a> - Boehm, Atkinson and Plass (1995), the paper that introduced the structure and the Fibonacci balance rule.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Rope_(data_structure)">Rope (data structure)</a> - Wikipedia, with complexity comparisons against flat strings.</li>',
]
page('rope/index.html', 'Ropes', body, 'cores/rope.js', demo_js, demo_html, 'ropeRender();', further)
