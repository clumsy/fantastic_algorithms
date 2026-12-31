import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to hire a bike. There are several offers. One costs a fixed price for the whole day, another so much an hour, and a third something of both. Which is the cheapest depends on how long you ride.</p>
<p>With three offers you see that at once. But imagine a website that compares ten thousand of them. New ones keep coming in, in no particular order, and thousands of people ask. One rides for two hours, the next one for six. It would be much too slow to go through all offers every time.</p>
<p>So the offers have to be stored in a clever way. Here is one that fits on half a page. Every place in it remembers <b>only a single offer</b>, and still nobody ever gets a wrong answer.</p>
<p>Programmers use it mostly in contests, when a step costs a fixed amount and something more for the distance.</p>
<p>I like it because the offers fight for their places by themselves.</p>

<h3 id="one-line-per-node">Four Offers for a Bike</h3>
<p>You can ride for 0 to 7 hours. The offers come one after the other:</p>
<table class="steps words">
<thead><tr><th>offer</th><th>fixed</th><th>per hour</th><th>for 3 hours</th></tr></thead>
<tbody>
<tr><td>A</td><td>7</td><td>–</td><td>7</td></tr>
<tr><td>B</td><td>–</td><td>2</td><td>6</td></tr>
<tr><td>C</td><td>4</td><td>0.50</td><td>5.50</td></tr>
<tr><td>D</td><td>2</td><td>1.50</td><td>6.50</td></tr>
</tbody>
</table>
<p>There is one place for everybody, and below it one for short rides and one for long ones. When a new offer comes, it is compared with the one in the first place, for a ride of <b>middle length</b>, here three hours. The cheaper one stays. And the loser?</p>
<p>Two offers change places at most once. If the loser is dearer in the middle, it can only be cheaper on <em>one</em> side. So look at both ends. If it is cheaper there, it goes to that side and fights for the place there. If it is cheaper at neither end, nobody will ever need it.</p>
<table class="steps words">
<thead><tr><th>comes</th><th>3 hours</th><th>stays</th><th>the loser</th></tr></thead>
<tbody>
<tr><td>A</td><td></td><td>A</td><td></td></tr>
<tr><td>B</td><td>6 against 7</td><td>B</td><td>A costs 7 for 7 hours, B 14. A goes to the long rides</td></tr>
<tr><td>C</td><td>5.50 against 6</td><td class="result">C</td><td>B is cheaper for 0 hours. B goes to the short rides</td></tr>
<tr><td>D</td><td>6.50 against 5.50</td><td>C</td><td>D goes to the short rides, loses to B there and is out</td></tr>
</tbody>
</table>
<p>In the end C is in the first place, B with the short rides and A with the long ones:</p>
<img src="img/tree.svg" alt="the prices of the four offers as straight lines for 0 to 7 hours, with the lowest price thick; below them three boxes, C for 0 to 7 hours, under it B for 0 to 3 and A for 4 to 7"/>

<h3 id="asking">Which Is the Cheapest for Seven Hours?</h3>
<p>Begin in the first place. C costs $4 + 7 \cdot 0.50 = 7.50$. Seven hours is a long ride, so go on to the right. A costs 7. That's all. The answer is A for 7.</p>
<p>For two hours you go to the left. C costs 5 and B costs 4, so B.</p>
<p>You only look at the places on one way down. Every step halves the number of hours that are left, so with a thousand different lengths it is ten steps, and with a million it is twenty. That holds no matter how many offers there are.</p>
<p>And can the right one be missing on this way? No. An offer is only ever sent away from a side where another one beats it. If it could win for seven hours, it has been sent to where seven hours are, or it has kept its place above.</p>

<h3 id="segments">An Offer Only for Some Hours</h3>
<p>Some offers are only for rides of two to five hours. Then the offer may not simply stand at the top. Put it where the piece fits exactly, here one half of the short rides and one half of the long ones. From there it fights its way down as before. For that you need a few more steps, but asking doesn't change at all.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on when the offers come:</p>
<ul>
<li><b>New ones come all the time, in any order, and people keep asking.</b> Take this.</li>
<li><b>All offers are known beforehand.</b> Then sort them by the price per hour and throw away those that are never the cheapest. That is the <a href="../convex-hull-trick/index.html">rubber band around the lines</a>. Asking is just as quick, and it is a little shorter to write.</li>
<li><b>Only a few offers.</b> Simply go through all of them.</li>
<li><b>Offers are withdrawn again.</b> This is hard here, because the losers are gone. If you know beforehand when each one ends, you can <a href="../offline-dynamic-connectivity/index.html">sort them by time</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Two offers may cross only once.</b> With straight lines that is always so. With a discount from the third hour on, it isn't, and then the loser might be cheaper on both sides.</p>
<p><b>Fix beforehand how long a ride can be.</b> You need the ends for comparing. If you aren't sure, choose them generously. A thousand million costs only thirty steps.</p>
<p><b>Do you want the dearest one?</b> Then turn all the signs round, or keep the larger one each time.</p>
<p><b>Large numbers.</b> Price per hour times hours can get very large. Think of that if your numbers have only 32 bits.</p>
<p>It is named after Li Chao, who showed it to Chinese students for the olympiad in computer science.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>new_offer(place, f) {           # hours from lo to hi
  if the place is empty: f takes it, done
  mid <- the middle of lo and hi
  g <- the offer in this place
  if f is cheaper than g for mid hours: swap f and g
  # g stays, f is the loser
  if f is cheaper for lo hours
    new_offer(left place, f)    # lo to mid
  else if f is cheaper for hi hours
    new_offer(right place, f)   # mid + 1 to hi
}

cheapest(x) {
  go from the first place down to where x is
  return the lowest price for x that you meet
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the four offers. Above are their prices, and the dashed line is always the lowest. Below you see who has which place. The one that is being fought for is orange. Then take more offers. How many of them are thrown out?</p>
'''
demo_js = ESC + r'''

const LC_CODE = ['an empty place: the offer takes it', 'who is cheaper in the middle stays', 'the loser is cheaper at one end: it goes there', 'the loser is cheaper nowhere: it is out', 'ask for every number of hours'];
const LC_COL = ['purple', 'blue', 'darkorange', 'gray', 'teal', 'brown', 'deeppink', 'black'];
let lcPlayer = null, lcLines = [], lcLo = 0, lcHi = 7;
function lcDraw(f) {
    const W = 480, L = 30, R = 440, T = 10, B = 160;
    const ys = []; f.lines.forEach(s => { ys.push(lineAt(s, s[2]), lineAt(s, s[3])); });
    const ymin = Math.min(0, ...ys), ymax = Math.max(6, ...ys);
    const X = x => L + (x - lcLo) / (lcHi - lcLo) * (R - L), Y = y => B - (y - ymin) / (ymax - ymin) * (B - T);
    let svg = '<svg viewBox="0 0 ' + W + ' 330" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the prices of the offers, and below them the places">';
    svg += '<line x1="' + L + '" y1="' + B + '" x2="' + R + '" y2="' + B + '" stroke="#999999"/>';
    for (let x = lcLo; x <= lcHi; x++) svg += '<text x="' + X(x) + '" y="' + (B + 12) + '" text-anchor="middle" font-size="9" fill="gray">' + x + '</text>';
    f.lines.forEach((s, i) => svg += '<line x1="' + X(s[2]) + '" y1="' + Y(lineAt(s, s[2])) + '" x2="' + X(s[3]) + '" y2="' + Y(lineAt(s, s[3])) + '" stroke="' + LC_COL[i % 8] + '" stroke-width="' + (i === f.cur ? 3 : 1.5) + '"' + (i === f.cur ? '' : ' stroke-opacity="0.7"') + '/>');
    const env = []; for (let x = lcLo; x <= lcHi; x++) { const v = Math.min(Infinity, ...f.lines.filter(s => s[2] <= x && x <= s[3]).map(s => lineAt(s, x))); if (v < Infinity) env.push(X(x) + ',' + Y(v)); }
    if (env.length) svg += '<polyline points="' + env.join(' ') + '" fill="none" stroke="black" stroke-width="1" stroke-dasharray="4,3"/>';
    // the tree, laid out by range
    const Y0 = 190, DY = 34;
    f.nodes.forEach(n => {
        const cx = X((n.lo + n.hi) / 2), cy = Y0 + n.depth * DY, w = Math.max(14, (X(n.hi) - X(n.lo)) * 0.9);
        if (n.parent) svg += '<line x1="' + X((n.parent.lo + n.parent.hi) / 2) + '" y1="' + (Y0 + (n.depth - 1) * DY + 9) + '" x2="' + cx + '" y2="' + (cy - 9) + '" stroke="#999999" stroke-width="0.7"/>';
        const hot = f.at && f.at.lo === n.lo && f.at.hi === n.hi;
        svg += '<rect x="' + (cx - w / 2) + '" y="' + (cy - 9) + '" width="' + w + '" height="18" fill="none" stroke="' + (hot ? 'darkorange' : '#999999') + '" stroke-width="' + (hot ? 2 : 0.8) + '"/>';
        if (n.line !== null) svg += '<text x="' + cx + '" y="' + (cy + 5) + '" text-anchor="middle" font-size="14" fill="' + LC_COL[n.line % 8] + '">' + String.fromCharCode(65 + n.line) + '</text>';
    });
    return svg + '</svg>';
}
function lcIndex(l) { return lcLines.findIndex(s => s[0] === l[0] && s[1] === l[1]); }   // the tree stores copies of the lines
function lcSnapshot(T) {                        // every node with its range, depth and line index
    const out = [], walk = (v, lo, hi, depth, parent) => {
        const ln = T.line[v], node = { lo, hi, depth, parent, line: ln === null ? null : lcIndex(ln) };
        out.push(node);
        const mid = Math.floor((lo + hi) / 2);
        if (T.kids[v][0]) walk(T.kids[v][0], lo, mid, depth + 1, node);
        if (T.kids[v][1]) walk(T.kids[v][1], mid + 1, hi, depth + 1, node);
    };
    walk(0, T.lo, T.hi, 0, null);
    return out;
}
function lcRun(fresh = false) {
    const segs = document.getElementById('lcseg').checked, k = +document.getElementById('lck').value, first = k === 4 && !segs && !fresh;
    lcLines = first ? [[0, 7, 0, 7], [2, 0, 0, 7], [0.5, 4, 0, 7], [1.5, 2, 0, 7]] : []; lcHi = first ? 7 : 15;
    for (let i = lcLines.length; i < k; i++) {
        const m = Math.floor(Math.random() * 7) / 2, c = Math.max(0, Math.round(19 - 6 * m + Math.random() * 9));
        let a = lcLo, b = lcHi;
        if (segs) { a = lcLo + Math.floor(Math.random() * 12); b = Math.min(lcHi, a + 3 + Math.floor(Math.random() * 10)); }
        lcLines.push([m, c, a, b]);
    }
    const T = new LiChaoTree(lcLo, lcHi), frames = [{ line: 0, lines: [], nodes: lcSnapshot(T).filter(n => n.line !== null || n.depth === 0), cur: -1, at: null, note: 'No offers yet. A ride takes ' + lcLo + ' to ' + lcHi + ' hours.' }];
    lcLines.forEach((s, i) => {
        T.add(s[0], s[1], s[2], s[3], e => {
            const name = l => l ? String.fromCharCode(65 + lcIndex(l)) : '';
            frames.push({ line: e.empty ? 0 : e.pushed ? 2 : 3, lines: lcLines.slice(0, i + 1), nodes: lcSnapshot(T), cur: i, at: e,
                note: 'Offer ' + String.fromCharCode(65 + i) + (s[2] > lcLo || s[3] < lcHi ? ', only for ' + s[2] + ' to ' + s[3] + ' hours,' : '') + ' comes. The place for ' + e.lo + ' to ' + e.hi + ' hours ' + (e.empty ? 'is empty, so ' + (e.kept ? name(e.kept) : 'it') + ' takes it.' : 'stays with the one that is cheaper for ' + Math.floor((e.lo + e.hi) / 2) + ' hours, ' + name(e.kept) + '. ' + (e.pushed ? name(e.pushed) + ' is cheaper for ' + (e.side ? 'longer' : 'shorter') + ' rides and goes ' + (e.side ? 'right.' : 'left.') : 'The other one is cheaper nowhere here, so it is out.')) });
        });
    });
    let okAll = true;
    for (let x = lcLo; x <= lcHi; x++) { const want = Math.min(Infinity, ...lcLines.filter(s => s[2] <= x && x <= s[3]).map(s => lineAt(s, x))); if (T.query(x) !== want) okAll = false; }
    frames.push({ line: 4, lines: lcLines, nodes: lcSnapshot(T), cur: -1, at: null, note: 'We ask for every number of hours from ' + lcLo + ' to ' + lcHi + '. ' + (okAll ? 'Each answer is the same as when all offers are compared.' : 'AN ANSWER IS WRONG.') + ' ' + lcSnapshot(T).filter(n => n.line !== null).length + ' places are taken.' });
    if (!lcPlayer) lcPlayer = new Player(document.getElementById('lcplayer'), { code: LC_CODE, frames: [], draw: lcDraw });
    lcPlayer.load(frames);
    lcPlayer.go(1e9);
}
function lcGrowth() {
    growthChart(document.getElementById('lcgrowth'), { sizes: [2000, 8000, 32000],
        make: n => ({ L: Array.from({ length: n }, () => [Math.floor(Math.random() * 2001) - 1000, Math.floor(Math.random() * 2e6) - 1e6]), Q: Array.from({ length: n }, () => Math.floor(Math.random() * 1e6)) }),
        methods: [{ name: 'with places', run: d => { const T = new LiChaoTree(0, 1e6); d.L.forEach(l => T.add(l[0], l[1])); let s = 0; d.Q.forEach(x => s += T.query(x)); return s; }, order: n => n * Math.log2(n) },
                  { name: 'compare all offers', run: d => { let s = 0; d.Q.forEach(x => { let b = Infinity; for (const l of d.L) { const v = l[0] * x + l[1]; if (v < b) b = v; } s += b; }); return s; }, order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <label>offers <select id="lck" onchange="lcRun()"><option selected>4</option><option>6</option><option>10</option></select></label>
  <label><input type="checkbox" id="lcseg" onchange="lcRun()" /> only for some hours</label>
  <button onClick="lcRun(true)">New offers</button>
  <div id="lcplayer"></div>
  <div id="lcgrowth"></div>
</div>'''
further = [
 '<li><a href="../segment-tree/index.html">Segment Trees with Lazy Propagation</a> - the tree it is built on, and the range splitting segments use.</li>',
]
page('li-chao-tree/index.html', 'Li Chao Trees', body, 'cores/li-chao-tree.js', demo_js, demo_html, 'lcRun(); lcGrowth();', further)
