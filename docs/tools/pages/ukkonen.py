import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Does a certain phrase occur in a book of a million letters? With the
right map of the book you find out in as many steps as the phrase has
letters. The length of the book plays no part.</p>
<p>The map is the suffix tree, and Ukkonen's algorithm
builds it in $O(n)$ time for a fixed alphabet. A suffix tree is a trie of
all the suffixes of a text with every chain of single-child nodes
squeezed into one edge, so it has at most $2n$ nodes, and every substring
of the text is a path from the root.</p>
<p>With it, a pattern of length $m$ is
found in $O(m)$, its occurrences are the leaves below it, the longest
repeated substring is the deepest internal node, and the number of
distinct substrings is the total length of the edges.</p>
<p>Weiner (1973) and
McCreight (1976) built it in linear time first; Ukkonen's version of 1995
reads the text left to right, one character at a time, which makes it the
one usually taught. Genome search, data compression and plagiarism
detection used suffix trees for decades; today
<a href="../suffix-array/index.html">Suffix Arrays and LCP</a> and <a href="../burrows-wheeler/index.html">Burrows-Wheeler Transform</a> often replace them to
save memory.</p>
<p>I like it because three tricks, none of them deep, turn a
quadratic structure into a linear one.</p>

<h3 id="the-tree">The Tree</h3>
<p>Append a character that does not occur in the text, such as
$\$$, so no suffix is a prefix of another and every suffix ends at a leaf.
An edge stores its label as two positions in the text, not as a copy, so
the tree takes $O(n)$ space even though the labels together are long.
Internal nodes are the places where two suffixes go different ways: the
substring spelled on the way to an internal node occurs at least twice.</p>
<img src="img/banana.svg" alt="the suffix tree of banana$, with leaves numbered 0 to 6 by where each suffix starts, edges labelled with substrings such as banana$, na and na$, and dashed suffix links from the node for ana to the node for na to the node for a" style="display: block; width: 75%; margin: 2em auto;"/>

<p>Look for "an". From the root, take the edge that begins with a, then
the one that begins with n. You haven't fallen off the tree, so "an"
occurs. The leaves below are $1$ and $3$, and those are the places where
it starts.</p>

<h3 id="ukkonens-tricks">Ukkonen's Tricks</h3>
<p>Adding the character $s_i$ means extending every suffix of $s_0 \dots
s_{i-1}$ by it. Done naively that is $O(i)$ work per character, $O(n^2)$
in all. Three observations remove almost all of it:</p>
<ul>
<li><b>Once a leaf, always a leaf.</b> A leaf's edge can end at "the
current end of the text", one shared counter, so all leaves grow by one
character with a single increment.</li>
<li><b>Stop at the first suffix that is already there.</b> If
$x s_i$ is already in the tree, so are all its shorter suffixes, and the
phase can end. The algorithm keeps the <em>active point</em>, the place
where the longest such implicit suffix ends, and a count of the suffixes
still waiting to be made explicit.</li>
<li><b>Suffix links.</b> After creating a branch for $c\alpha$, the next
suffix to handle is $\alpha$. Every internal node for $c\alpha$ keeps a link
to the node for $\alpha$, so the algorithm jumps there instead of walking
from the root, then <em>skips down</em> edges by their lengths without
comparing characters.</li>
</ul>
<p>Each character becomes a new leaf at most once and the active point
moves forward along the text, so the total work is $O(n)$ times the cost
of looking up a child, $O(1)$ for a fixed alphabet. On $200{,}000$
random DNA letters the tree had $324{,}894$ nodes and took about $130$ ms in
Node; the tests compare every query with brute force on $600$ random
strings.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>for i in 0 .. n - 1 {                    # add s[i]
  leaf_end <- i + 1; remaining <- remaining + 1
  while remaining > 0 {
    if the active point can be extended by s[i]: move it one step; break      # trick 2
    add a leaf for s[i] at the active point, splitting its edge if inside one
    link the previous new internal node to this one                            # suffix links
    remaining <- remaining - 1
    move the active point to the next shorter suffix: follow the suffix link, or shorten from the root
    skip down edges by length while the active length exceeds them              # trick 3
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type a text (up to 30 characters) to see its suffix tree, then search
it for a pattern.</p>
'''
demo_js = ESC + r'''

let ukT = null;
function ukDraw() {
    const T = ukT, X = new Array(T.start.length), D = new Array(T.start.length).fill(0);
    let c = 0;
    const place = (v, d) => { D[v] = d; const kids = [...T.next[v].entries()].sort((a, b) => a[0] < b[0] ? -1 : 1).map(e => e[1]); if (!kids.length) { X[v] = c++; return; } kids.forEach(w => place(w, d + 1)); X[v] = (X[kids[0]] + X[kids[kids.length - 1]]) / 2; };
    place(0, 0);
    const maxD = Math.max(...D), px = v => 20 + X[v] / Math.max(1, c - 1) * 440, py = v => 20 + D[v] * Math.min(70, 280 / Math.max(1, maxD));
    let svg = '<svg viewBox="0 0 480 ' + (py(0) + maxD * Math.min(70, 280 / Math.max(1, maxD)) + 30) + '" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the suffix tree">';
    const fmt = t => t.replace('\u0000', '$');
    for (let v = 0; v < T.start.length; v++) for (const w of T.next[v].values()) {
        const lab = fmt(T.s.slice(T.start[w], T.end[w])), short = lab.length > 5 ? lab.slice(0, 4) + '…' : lab;
        svg += '<line x1="' + px(v) + '" y1="' + py(v) + '" x2="' + px(w) + '" y2="' + py(w) + '" stroke="currentColor" stroke-width="0.8"/><text x="' + (px(v) + 0.72 * (px(w) - px(v)) + 4) + '" y="' + (py(v) + 0.72 * (py(w) - py(v))) + '" font-size="11" fill="blue"><title>' + escapeHtml(lab) + '</title>' + escapeHtml(short) + '</text>';
    }
    for (let v = 0; v < T.start.length; v++) svg += T.isLeaf[v] ? '<rect x="' + (px(v) - 4) + '" y="' + (py(v) - 4) + '" width="8" height="8" fill="#eeeeee" stroke="currentColor"/>' : '<circle cx="' + px(v) + '" cy="' + py(v) + '" r="' + (v ? 4 : 5) + '" fill="' + (v ? 'white' : 'currentColor') + '" stroke="currentColor"/>';
    document.getElementById('ukfig').innerHTML = svg + '</svg>';
}
function ukRun() {
    const s = document.getElementById('uks').value.slice(0, 30);
    if (!s) return;
    ukT = suffixTree(s); ukDraw();
    const lr = longestRepeat(ukT);
    document.getElementById('uknote').textContent = s.length + ' characters, ' + ukT.start.length + ' nodes (' + ukT.isLeaf.filter(Boolean).length + ' leaves); ' + distinctSubstrings(ukT) + ' distinct substrings; the longest repeated substring is ' + (lr ? '"' + lr + '"' : 'empty') + '.';
    ukFind();
}
function ukFind() {
    const p = document.getElementById('ukp').value;
    document.getElementById('ukfind').textContent = p ? '"' + p + '" ' + (contains(ukT, p) ? 'occurs ' + countOccurrences(ukT, p) + ' time' + (countOccurrences(ukT, p) > 1 ? 's' : '') + '.' : 'does not occur.') : '';
}
'''
demo_html = r'''
<div id="demo">
  <p><label>text <input id="uks" value="mississippi" maxlength="30" size="24" oninput="ukRun()" /></label>
  <label>pattern <input id="ukp" value="ssi" size="10" oninput="ukFind()" /></label></p>
  <div id="ukfig"></div>
  <p id="uknote"></p>
  <p id="ukfind"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01206331">On-Line Construction of Suffix Trees</a> - Ukkonen (1995).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/321941.321946">A Space-Economical Suffix Tree Construction Algorithm</a> - McCreight (1976).</li>',
]
page('ukkonen/index.html', "Suffix Trees by Ukkonen's Algorithm", body, 'cores/ukkonen.js', demo_js, demo_html, 'ukRun();', further)
