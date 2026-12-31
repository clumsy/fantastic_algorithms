import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have two versions of a text and want to know what has changed between them. Which letters were added, which were taken out, which replaced? For two short words you see it. For two long texts a computer fills in a large table.</p>
<p>And the table is the trouble. For two texts with $100{,}000$ letters it has ten thousand million squares. That fits into hardly any memory. Yet you need it only for one thing. At the end you follow the way back through it.</p>
<p>Can you find the way without keeping the table? You can. You calculate it twice, once from the beginning and once from the end, and both times forget everything but the last row. Where the two meet, you learn one single point of the way. That is enough to go on.</p>
<p>Programs that compare genes work like that, and so do some that show changes in files.</p>
<p>I like it because you find a way through a table that nobody has ever seen as a whole.</p>

<h3 id="split-in-the-middle">TEAM and STREAM</h3>
<p>How many changes turn TEAM into STREAM? A change is adding a letter, taking one out or replacing one. Here you see it quickly. Put an S in front and an R after the T, so two.</p>
<p>Now let us do it the way the program does. Cut TEAM in the middle, into TE and AM. The front part of STREAM must have come from TE and the rest from AM. <b>But where does the front part end?</b> We try all seven possibilities:</p>
<table class="steps">
<thead><tr><th>front part</th><th>TE into it</th><th>the rest</th><th>AM into it</th><th>together</th></tr></thead>
<tbody>
<tr><td></td><td>2</td><td>STREAM</td><td>4</td><td>6</td></tr>
<tr><td>S</td><td>2</td><td>TREAM</td><td>3</td><td>5</td></tr>
<tr><td>ST</td><td>2</td><td>REAM</td><td>2</td><td>4</td></tr>
<tr><td>STR</td><td>2</td><td>EAM</td><td>1</td><td>3</td></tr>
<tr><td>STRE</td><td>2</td><td>AM</td><td>0</td><td class="result">2</td></tr>
<tr><td>STREA</td><td>3</td><td>M</td><td>1</td><td>4</td></tr>
<tr><td>STREAM</td><td>4</td><td></td><td>2</td><td>6</td></tr>
</tbody>
</table>
<p>The smallest sum is in the fifth row. So STREAM is cut into STRE and AM. Now there are two small questions in place of one large one. How does TE become STRE, and how does AM become AM? Each of them is cut in the middle again. As soon as only one letter is left, you see the answer.</p>
<p>In the end you know what happened to every letter:</p>
<table class="steps">
<tbody>
<tr><td>–</td><td>T</td><td>–</td><td>E</td><td>A</td><td>M</td></tr>
<tr><td class="result">S</td><td>T</td><td class="result">R</td><td>E</td><td>A</td><td>M</td></tr>
</tbody>
</table>

<h3 id="the-table">Where Do the Numbers Come From?</h3>
<p>For the second column you need to know how TE turns into <em>every</em> beginning of STREAM. That is one row of the large table. And for each row you only need the one before it. A square looks at its neighbour above, the one on its left and the one between them, and takes the best. So you keep two rows and forget the others.</p>
<p>For the fourth column you do the same from behind. Read both words backwards, then "how does AM become the rest" is again "how does a word become a beginning".</p>
<p>Two times two rows, and you have all fourteen numbers. In the picture the way crosses the middle line at the orange point:</p>
<img src="img/grid.svg" alt="a grid with TEAM down the side and STREAM along the top; the blue way goes from the top left to the bottom right and crosses the middle line at an orange point after STRE; the two rectangles that are left to solve are light blue"/>

<h3 id="why-it-costs-only-twice">Isn't That Twice the Work?</h3>
<p>Yes, but no more than that. The first time you calculate the whole table. After that two rectangles are left, and together they are half as large as the whole. You see that in the picture. Two quarters fall away, whatever point the way goes through. Next it is a quarter, then an eighth:</p>
<p>$$1 + \tfrac12 + \tfrac14 + \tfrac18 + \cdots = 2.$$</p>
<p>So for twice the time you need a tiny bit of the memory. With $100{,}000$ letters each it is not tens of gigabytes but less than one megabyte.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how long the texts are, and on how much you want to know:</p>
<ul>
<li><b>Long texts, and you want to know what has changed where.</b> Take this.</li>
<li><b>Only how many changes there are.</b> Then two rows are enough, and you needn't cut anything.</li>
<li><b>Up to a few thousand letters.</b> Then simply keep the <a href="../dynamic-programming/index.html#two-sequences">whole table</a>. That is quicker and easier to write.</li>
<li><b>Only how many changes, but very quickly.</b> See <a href="../myers-bit-parallel/index.html">64 squares at once</a>.</li>
<li><b>Two versions of a file with few changes.</b> Then it is enough to look close to the straight line through the table. Programs for that take advantage of it.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Read both words backwards.</b> If you turn round only one of them, you get numbers, but they mean nothing.</p>
<p><b>Several places may be equally good.</b> Then there are several best ways. Take one of them, for example always the first.</p>
<p><b>When only one letter is left.</b> Look whether it occurs in the other piece. If so, put it there. Otherwise replace any one.</p>
<p><b>Not every change costs the same.</b> With genes a long gap is cheaper than many short ones. Then you have to remember a little more at the place where you cut.</p>
<p>Dan Hirschberg published it in 1975. He was a student at the time.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>last_row(a, b) {    # from a to each beginning of b
  row <- 0, 1, 2, ..., length of b
  for each letter of a
    work out the next row from row, and forget row
  return row
}

changes(a, b) {
  if a or b is empty: add or take out all the letters
  if a has one letter: put it where it occurs in b
  cut a in the middle into front and back
  F <- last_row(front, b)
  B <- last_row(back read backwards, b read backwards)
  k <- the place with the smallest
       F[k] + B[length of b - k]
  return changes(front, first k letters of b)
       + changes(back, the rest of b)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type in two words and go through it cut by cut. The rectangle with the thick edge is being cut, and above its middle line stand the sums. The smallest one is orange. At the end you see the way and what has changed. Then try two longer words that have little in common.</p>
'''
demo_js = ESC + r'''

const HB_CODE = ['begin with the whole table', 'one pass from the front and one from behind', 'the way crosses the middle where the sum is smallest', 'do the same with the two rectangles that are left', 'put everything together'];
let hbPlayer = null, hbA = '', hbB = '';
function hbDraw(f) {
    const m = hbA.length, n = hbB.length, S = Math.max(18, Math.min(30, Math.floor(440 / Math.max(m, n, 1)))), L = 36, T = 22;
    const gx = j => L + j * S, gy = i => T + i * S;
    let svg = '<svg viewBox="0 0 ' + (L + n * S + 20) + ' ' + (T + m * S + 20) + '" width="' + (L + n * S + 20) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the table for both words with the rectangles that are left">';
    f.done.forEach(s => svg += '<rect x="' + gx(s.c0) + '" y="' + gy(s.r0) + '" width="' + (s.c1 - s.c0) * S + '" height="' + (s.r1 - s.r0) * S + '" fill="#999999" fill-opacity="0.18" stroke="#999999"/>');
    for (let i = 0; i <= m; i++) svg += '<line x1="' + gx(0) + '" y1="' + gy(i) + '" x2="' + gx(n) + '" y2="' + gy(i) + '" stroke="#999999" stroke-opacity="0.35" stroke-width="0.5"/>';
    for (let j = 0; j <= n; j++) svg += '<line x1="' + gx(j) + '" y1="' + gy(0) + '" x2="' + gx(j) + '" y2="' + gy(m) + '" stroke="#999999" stroke-opacity="0.35" stroke-width="0.5"/>';
    hbB.split('').forEach((ch, j) => svg += '<text x="' + (gx(j) + S / 2) + '" y="' + (T - 6) + '" text-anchor="middle" font-size="12">' + escapeHtml(ch) + '</text>');
    hbA.split('').forEach((ch, i) => svg += '<text x="' + (L - 18) + '" y="' + (gy(i) + S / 2 + 4) + '" text-anchor="middle" font-size="12">' + escapeHtml(ch) + '</text>');
    if (f.cur) {
        const s = f.cur;
        svg += '<rect x="' + gx(s.c0) + '" y="' + gy(s.r0) + '" width="' + (s.c1 - s.c0) * S + '" height="' + (s.r1 - s.r0) * S + '" fill="none" stroke="darkorange" stroke-width="2.5"/>';
        svg += '<line x1="' + gx(s.c0) + '" y1="' + gy(s.mid) + '" x2="' + gx(s.c1) + '" y2="' + gy(s.mid) + '" stroke="darkorange" stroke-dasharray="4,3"/>';
        s.sums.forEach((v, j) => svg += '<text x="' + gx(s.c0 + j) + '" y="' + (gy(s.mid) - 4) + '" text-anchor="middle" font-size="11" fill="' + (s.c0 + j === s.k ? 'darkorange' : 'gray') + '">' + v + '</text>');
        svg += '<circle cx="' + gx(s.k) + '" cy="' + gy(s.mid) + '" r="4.5" fill="darkorange"/>';
    }
    f.points.forEach(([r, c]) => svg += '<circle cx="' + gx(c) + '" cy="' + gy(r) + '" r="3" fill="darkorange"/>');
    if (f.path) svg += '<polyline points="' + f.path.map(([i, j]) => gx(j) + ',' + gy(i)).join(' ') + '" fill="none" stroke="blue" stroke-width="2.5"/>';
    svg += '</svg>';
    if (f.pairs) svg += '<pre class="hbalign">' + escapeHtml(f.pairs.map(p => p[0]).join(' ')) + '\n' + escapeHtml(f.pairs.map(p => p[1]).join(' ')) + '</pre>';
    return svg;
}
function hbRun() {
    hbA = document.getElementById('hba').value.slice(0, 24); hbB = document.getElementById('hbb').value.slice(0, 24);
    const frames = [], done = [], points = [];
    const pairs = hirschberg(hbA, hbB, s => {
        const a = hbA.slice(s.r0, s.r1), b = hbB.slice(s.c0, s.c1), mid = s.mid - s.r0;
        const F = lastRow(a.slice(0, mid), b), B = lastRow(rev(a.slice(mid)), rev(b)), sums = F.map((v, j) => v + B[b.length - j]);
        frames.push({ line: 2, cur: { ...s, sums }, done: done.slice(), points: points.slice(), note: (t => t(hbA.slice(s.r0, s.mid)) + ' belongs to ' + t(hbB.slice(s.c0, s.k)) + ', and ' + t(hbA.slice(s.mid, s.r1)) + ' to ' + t(hbB.slice(s.k, s.c1)) + '. This piece takes ' + s.cost + ' change' + (s.cost === 1 ? '' : 's') + '.')(w => w || 'nothing') });
        done.push(s); points.push([s.mid, s.k]);
    });
    let i = 0, j = 0; const path = [[0, 0]];
    pairs.forEach(([x, y]) => { if (x !== '-') i++; if (y !== '-') j++; path.push([i, j]); });
    const m = hbA.length, n = hbB.length;
    frames.unshift({ line: 0, cur: null, done: [], points: [], note: 'The whole table has ' + (m + 1) * (n + 1) + ' squares. We only ever keep two rows with ' + (n + 1) + '.' });
    frames.push({ line: 4, cur: null, done, points, path, pairs, note: 'It takes ' + alignmentCost(pairs) + ' changes, found with ' + done.length + ' cuts. The whole table says ' + editTable(hbA, hbB)[m][n] + ' too.' });
    if (!hbPlayer) hbPlayer = new Player(document.getElementById('hbplayer'), { code: HB_CODE, frames: [], draw: hbDraw });
    hbPlayer.load(frames);
    hbPlayer.go(1e9);
}
function hbExample(a, b) { document.getElementById('hba').value = a; document.getElementById('hbb').value = b; hbRun(); }
'''
demo_html = r'''
<script src="../player.js"></script>
<style>.hbalign { font-size: 0.9em; margin: 0.4em 0; }</style>
<div id="demo">
  <label>from <input id="hba" value="TEAM" maxlength="24" size="16" oninput="hbRun()" /></label>
  <label>to <input id="hbb" value="STREAM" maxlength="24" size="16" oninput="hbRun()" /></label>
  <button onClick="hbExample('GATTACAGATTACA', 'GCATGCTAGGATC')">DNA</button>
  <button onClick="hbExample('intention', 'execution')">intention, execution</button>
  <div id="hbplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/360825.360861">A Linear Space Algorithm for Computing Maximal Common Subsequences</a> - Hirschberg (1975).</li>',
 '<li><a rel="external" href="https://doi.org/10.1093/bioinformatics/4.1.11">Optimal Alignments in Linear Space</a> - Myers and Miller (1988), with affine gaps.</li>',
 '<li><a href="../dynamic-programming/index.html#two-sequences">Dynamic Programming, Pattern by Pattern</a> - the two-sequence pattern this saves memory for.</li>',
 '<li><a href="../myers-bit-parallel/index.html">Myers\' Bit-Parallel Edit Distance</a> - the distance alone, a machine word of the table at a time.</li>',
]
page('hirschberg/index.html', "Hirschberg's Algorithm", body, 'cores/hirschberg.js', demo_js, demo_html, 'hbRun();', further)
