import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A teacher has a suspicion. Somewhere in this long essay a whole passage comes up twice. But where? And how long is the longest one?</p>
<p>You could compare each place with every other. With 200,000 letters that makes 20 thousand million pairs. A computer is busy with that for a while.</p>
<p>It is much quicker if you draw a tree first. In it are <b>all endings of the text</b>, from each letter to the very end. Endings that begin in the same way go the same way at first. Where they differ, the way forks. And so every fork tells you: what leads up to here comes up at least twice.</p>
<p>My computer needs an eighth of a second to draw the tree for 200,000 letters. Then you can also ask it whether a piece is in the text, how often and where.</p>
<p>I like it because three simple remarks turn a hopelessly slow method into a quick one.</p>

<h3 id="the-tree">All Endings of "cocoa"</h3>
<p>There are five: cocoa, ocoa, coa, oa and a. Two begin with co, two with o, and one with a. So there are three ways at the start:</p>
<img src="img/tree.svg" alt="a tree that begins on the left; with co you come to a blue fork from which coa and a lead on, with o to another fork from which also coa and a lead on, and a leads straight to an end; on the right stand the five endings"/>
<p>There is a lot you can read off:</p>
<table class="steps words">
<thead><tr><th>question</th><th>in the tree</th><th>answer</th></tr></thead>
<tbody>
<tr><td>Is "oc" in it?</td><td>o, then the way that begins with c</td><td>yes</td></tr>
<tr><td>Is "ca" in it?</td><td>c, and then only o goes on</td><td>no</td></tr>
<tr><td>How often is "o" in it?</td><td>two ends behind the fork</td><td>twice</td></tr>
<tr><td>The longest that comes up twice?</td><td>the fork furthest along</td><td class="result">co</td></tr>
</tbody>
</table>
<p>A tree for a million letters has at most two million forks and ends. And the letters needn't be written on it. It is enough to note "from the third letter to the fifth".</p>

<h3 id="ukkonens-tricks">Letter by Letter</h3>
<p>Now build it. Read the word from left to right, and after each letter all endings so far should be in the tree:</p>
<table class="steps words">
<thead><tr><th>letter</th><th>have an end of their own</th><th>lie inside another one</th></tr></thead>
<tbody>
<tr><td>c</td><td>c</td><td></td></tr>
<tr><td>o</td><td>co, o</td><td></td></tr>
<tr><td>c</td><td>coc, oc</td><td>c</td></tr>
<tr><td>o</td><td>coco, oco</td><td>co, o</td></tr>
<tr><td>a</td><td>cocoa, ocoa, <b>coa, oa, a</b></td><td></td></tr>
</tbody>
</table>
<p>It looks as if you had to lengthen all the endings for each letter. That would be far too slow. But you needn't:</p>
<ul>
<li><b>Ends grow by themselves.</b> On the way to an end, write "from here to the last letter". Then "coc" becomes "coco" without anybody doing anything.</li>
<li><b>What lies inside another one can wait.</b> After the fourth letter co lies at the beginning of coco. Then o lies inside oco as well, and you needn't check that. You just remember that two are waiting.</li>
<li><b>Jump instead of beginning again.</b> When the a comes, co can't go on to a anywhere. So make a fork behind co. The next one waiting is o, that is the same without its first letter. Put up a sign from the fork co to the fork o, orange in the picture, and next time you get there in one step.</li>
</ul>

<h3 id="how-much">Why Is That Quick?</h3>
<p>Each ending waits for a while, and then it gets its own end. That happens to it only once. So with a million letters you put in at most a million ends, and each time make at most one fork.</p>
<p>And the place where you are only moves forward through the text. In the end it is a few steps for each letter, no matter how long the text is.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>There are several ways to have all endings at hand:</p>
<ul>
<li><b>What comes up twice, what do two texts have in common, where exactly?</b> A tree shows it best.</li>
<li><b>The text is long and there is little memory.</b> Then take the <a href="../suffix-array/index.html">sorted list of endings</a>. It can do nearly the same and is much smaller. Today that is the usual way.</li>
<li><b>Only "is it in there?" and "how often?".</b> Then a <a href="../suffix-automaton/index.html">house with doors</a> is easier to write.</li>
<li><b>The text should be small on the disk too.</b> Then see <a href="../burrows-wheeler/index.html">sort the letters by what follows</a>.</li>
<li><b>One question about one text.</b> Then just <a href="../kmp/index.html">read it once</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Put a sign at the very end that comes up nowhere else,</b> such as $. In "papa" the ending pa is also the beginning of papa. Without the sign it would never get an end of its own.</p>
<p><b>Two texts in one tree?</b> Put them one behind the other, each with a sign of its own. A fork that has ends of both behind it shows something they have in common.</p>
<p><b>The way may be longer than one line.</b> When you jump to a sign and want to go on for five letters, there may be a fork on the way. Then you have to change lines there.</p>
<p><b>It is easy to get wrong.</b> Test it with very short words made of two letters, and compare with a slow method.</p>
<p>Peter Weiner found the first quick method in 1973 and Edward McCreight a simpler one in 1976. The one here, letter by letter, is by Esko Ukkonen from 1995. The tree is called a suffix tree.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>waiting <- 0;  place <- the start of the tree
for each letter c {
  all ends grow by themselves
  waiting <- waiting + 1
  while waiting > 0 {
    if from place it goes on with c {
      place <- one letter further
      stop for this letter      # the shorter ones too
    }
    if place is in the middle of a line: make a fork
    put in a new end that begins with c
    sign from the fork made before to this one
    waiting <- waiting - 1
    place <- follow the sign       # one letter less
  }
}

is_in_text(piece) {
  walk from the start along the letters of piece
  return did you get to the end of piece?
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the tree for "cocoa", from top to bottom. Circles are forks and squares are ends. The sign $ marks the end of the text. Now type in a word of your own. Which one has many forks, and which has none at all?</p>
'''
demo_js = ESC + r'''

let ukT = null;
function ukDraw() {
    const T = ukT, X = new Array(T.start.length), D = new Array(T.start.length).fill(0);
    let c = 0;
    const place = (v, d) => { D[v] = d; const kids = [...T.next[v].entries()].sort((a, b) => a[0] < b[0] ? -1 : 1).map(e => e[1]); if (!kids.length) { X[v] = c++; return; } kids.forEach(w => place(w, d + 1)); X[v] = (X[kids[0]] + X[kids[kids.length - 1]]) / 2; };
    place(0, 0);
    const maxD = Math.max(...D), px = v => 20 + X[v] / Math.max(1, c - 1) * 440, py = v => 20 + D[v] * Math.min(70, 280 / Math.max(1, maxD));
    let svg = '<svg viewBox="0 0 480 ' + (py(0) + maxD * Math.min(70, 280 / Math.max(1, maxD)) + 30) + '" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the tree of all endings">';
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
    document.getElementById('uknote').textContent = s.length + (s.length === 1 ? ' letter' : ' letters') + ' with ' + distinctSubstrings(ukT) + ' different pieces. ' + (lr ? 'The longest that comes up twice is “' + lr + '”.' : 'Nothing comes up twice.');
    ukFind();
}
function ukFind() {
    const p = document.getElementById('ukp').value;
    document.getElementById('ukfind').textContent = p ? '“' + p + '” ' + (contains(ukT, p) ? 'comes up ' + (countOccurrences(ukT, p) > 1 ? countOccurrences(ukT, p) + ' times.' : 'once.') : 'isn’t in the text.') : '';
}
'''
demo_html = r'''
<div id="demo">
  <p><label>text <input id="uks" value="cocoa" maxlength="30" size="24" oninput="ukRun()" /></label>
  <label>look for <input id="ukp" value="o" size="10" oninput="ukFind()" /></label></p>
  <div id="ukfig"></div>
  <p id="uknote"></p>
  <p id="ukfind"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01206331">On-Line Construction of Suffix Trees</a> - Ukkonen (1995).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/321941.321946">A Space-Economical Suffix Tree Construction Algorithm</a> - McCreight (1976).</li>',
]
page('ukkonen/index.html', "Suffix Trees by Ukkonen's Algorithm", body, 'cores/ukkonen.js', demo_js, demo_html, 'ukRun();', further)
