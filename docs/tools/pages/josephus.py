import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Children stand in a circle and count, one, two, three. Whoever is three has to go, and the counting goes on with the next child. This is repeated until only one is left, and this one has won. Where do you have to stand to win?</p>
<p>With five children you can play it through. With a hundred that takes a while, and with a million you wouldn't want to. But there is a short way to calculate it. You can do it in your head.</p>
<p>It is an old puzzle. People like to use it to show how to make a large problem out of the next smaller one. You find that step in many programs.</p>
<p>I like it because at first it looks like pure chance, and then there is an order in it that a child can understand.</p>

<h3 id="the-recurrence">Five Children</h3>
<p>They have the numbers 1 to 5, and every third one goes. The counting begins with child 1.</p>
<table class="steps words">
<thead><tr><th>who counts</th><th>goes</th><th>still there</th></tr></thead>
<tbody>
<tr><td>1, 2, 3</td><td>3</td><td>1, 2, 4, 5</td></tr>
<tr><td>4, 5, 1</td><td>1</td><td>2, 4, 5</td></tr>
<tr><td>2, 4, 5</td><td>5</td><td>2, 4</td></tr>
<tr><td>2, 4, 2</td><td>2</td><td class="result">4</td></tr>
</tbody>
</table>
<p>So child 4 wins. Now the quick way. Look at the circle after the first child has gone. Four are left, and the counting begins with child 4. <b>That is the same game with four children.</b> Only the numbers have moved, because the first one is now called 4 and not 1.</p>
<img src="img/circle.svg" alt="two circles; on the left five children 1 to 5, of whom 3 has gone; on the right the same four children, but counted anew beginning with child 4, so that 4 is the first, 5 the second, 1 the third and 2 the fourth"/>
<p>So if you know who wins with four, you know who wins with five. Go three places further. If you get past the end of the circle, begin again in front.</p>

<h3 id="the-sum">Always Three Further</h3>
<p>Begin with a single child. It wins, and it stands in place 1. After that always add 3, and if the result is larger than the number of children, take that number away until it fits:</p>
<table class="steps">
<thead><tr><th>children</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th></tr></thead>
<tbody>
<tr><td>3 further</td><td></td><td>4</td><td>5</td><td>5</td><td>4</td><td>7</td><td>4</td></tr>
<tr><td>winner</td><td>1</td><td>2</td><td>2</td><td>1</td><td class="result">4</td><td>1</td><td>4</td></tr>
</tbody>
</table>
<p>With five children it is 4, just as in the game. And for a hundred you add a hundred times. No circle is needed any more, and you needn't remember who has gone.</p>
<p>In the oldest story of this kind there are 41 people, and every third one goes. The best place is 31.</p>

<h3 id="every-second-person">If Every Second One Goes</h3>
<p>Then it is even simpler. Take eight children. In the first round 2, 4, 6 and 8 go, and then it is the turn of 1 again. Now four are left, and the same happens, then two, and in the end child 1 has won. That works whenever the number can be halved until one is left. With 2, 4, 8, 16, 32 children and so on <b>the first one always wins</b>.</p>
<p>And with eleven? Let three go, then eight are left:</p>
<img src="img/eight.svg" alt="eleven children in a circle; 2, 4 and 6 have gone and are grey; eight are left, and the counting goes on with child 7, who is blue"/>
<p>Children 2, 4 and 6 have gone, and now it is the turn of 7. There are eight left, and with eight the one who begins wins. So 7 wins.</p>
<p>For any number it goes like this. Take away the largest of 2, 4, 8, 16 and so on that fits. Double what is left and add 1. For 41 that is $41 - 32 = 9$, and $2 \cdot 9 + 1 = 19$.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you want to know:</p>
<ul>
<li><b>Who wins?</b> Add up as in the table. Even for a million children that takes no time at all.</li>
<li><b>Every second one goes.</b> Take the short formula.</li>
<li><b>In which order do they go?</b> For that you have to play it. If you keep in a <a href="../fenwick-tree/index.html">Fenwick tree</a> who is still there, you find the next one quickly even in a large circle.</li>
<li><b>Thousands of millions of children.</b> Then take whole rounds at once. In one round every third one goes, so soon there are only a few left.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Does the counting begin with 0 or 1?</b> Programs often begin with 0. Then you take the remainder after dividing, and add 1 only at the very end.</p>
<p><b>Who is the first to count?</b> Here the first one to go is child 3. If you begin with the child after number 1, everything moves by one.</p>
<p><b>Take the number of children of this step away.</b> With five children in all, but only two in this step, you take away 2 and not 5.</p>
<p><b>Take it away more than once if you have to.</b> For two children you come to 4, and that is two too many. For large steps it may take several times.</p>
<p>The puzzle is named after Flavius Josephus. In the year 67 he was caught in a cave with his soldiers. They drew lots to decide who had to die, and he was one of the last two. In his own book he doesn't say anything about a trick.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>winner(n, k) {       # n children, every k-th one goes
  w <- 1              # one child alone wins
  for m in 2 .. n {
    w <- w + k
    while w > m: w <- w - m
  }
  return w
}

winner_of_every_second(n) {
  p <- the largest of 1, 2, 4, 8, ... up to n
  return 2 * (n - p) + 1
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the game with five children. Then take eleven and let every second one go. Who is it whose turn comes when exactly eight are left? You can also ask the player to let you guess who has to go next.</p>
'''
demo_js = ESC + r'''

const JO_CODE = ['everybody is in the circle', 'count on, and the last one has to go', 'only one is left and has won'];
let joPlayer = null, joN = 5;
function joDraw(f) {
    const n = joN, cx = 240, cy = 150, R = Math.min(125, 40 + n * 4), r = Math.max(6, Math.min(15, 330 / n));
    let svg = '<svg viewBox="0 0 480 300" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the circle">';
    for (let p = 0; p < n; p++) {
        const a = Math.PI / 2 - 2 * Math.PI * p / n, x = cx + R * Math.cos(a), y = cy - R * Math.sin(a), gone = f.gone.has(p), hot = p === f.cur;
        svg += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="' + r + '" fill="' + (hot ? '#ffe2d9' : gone ? 'none' : p === f.survivor ? '#dde6ff' : 'white') + '" stroke="' + (hot ? 'darkorange' : gone ? '#999999' : 'black') + '"' + (gone && !hot ? ' stroke-dasharray="2,2"' : '') + '/>';
        if (n <= 24 || p % 5 === 4 || p === f.survivor) svg += '<text x="' + x.toFixed(1) + '" y="' + (y + r / 3).toFixed(1) + '" text-anchor="middle" font-size="' + Math.max(8, Math.min(12, r)) + '"' + (gone && !hot ? ' fill="gray"' : '') + '>' + (p + 1) + '</text>';
    }
    svg += '<text x="' + cx + '" y="' + (cy + 5) + '" text-anchor="middle" font-size="13" fill="gray">' + (n - f.gone.size) + ' left</text>';
    return svg + '</svg>';
}
// the question before a step (player.js)
function joAsk(f, g, player) {
    if (g.line !== 1) return null;
    const left = player.frames().filter(x => x.line > 0).map(x => x.line === 1 ? x.cur : x.survivor).filter(p => !g.gone.has(p)).sort((a, b) => a - b), at = left.indexOf(g.cur), n = left.length;
    const c = Player.choices(g.cur, [left[(at + 1) % n], left[(at + n - 1) % n]], v => String(v + 1)), k = document.getElementById('jok').value;
    return c && { ...c, q: (f.line === 0 ? 'Counting begins.' : (f.cur + 1) + ' has gone.') + ' Who has to go next?', why: 'Count to ' + k + ', ' + (f.line === 0 ? 'and begin with child 1.' : 'and begin with the one after ' + (f.cur + 1) + '. Leave out all who have gone.') };
}

function joRun() {
    joN = +document.getElementById('jon').value; const k = +document.getElementById('jok').value;
    const order = eliminationOrder(joN, k), J = josephus(joN, k), gone = new Set();
    const frames = [{ line: 0, gone: new Set(), cur: -1, survivor: -1, note: joN + ' children, and every ' + { 2: 'second', 3: 'third', 5: 'fifth', 7: 'seventh' }[k] + ' one goes. The sum says that child ' + (J + 1) + ' wins' + (k === 2 ? ', and the short formula says ' + (josephusTwo(joN) + 1) + ' too.' : '.') }];
    order.slice(0, -1).forEach((p, i) => { frames.push({ line: 1, gone: new Set(gone), cur: p, survivor: -1, note: 'Child ' + (p + 1) + ' has to go. Now ' + (joN - i - 1) + (joN - i - 1 === 1 ? ' is' : ' are') + ' left.' }); gone.add(p); });
    frames.push({ line: 2, gone: new Set(gone), cur: -1, survivor: order[joN - 1], note: 'Child ' + (order[joN - 1] + 1) + ' has won, as the sum said.' });
    if (!joPlayer) joPlayer = new Player(document.getElementById('joplayer'), { code: JO_CODE, frames: [], draw: joDraw, ask: joAsk });
    joPlayer.load(frames);
    joPlayer.go(0);
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>children <select id="jon" onchange="joRun()"><option selected>5</option><option>7</option><option>11</option><option>16</option><option>41</option><option>100</option></select></label>
  <label>who goes: number <select id="jok" onchange="joRun()"><option>2</option><option selected>3</option><option>5</option><option>7</option></select></label>
  <div id="joplayer"></div>
</div>'''
further = [
 '<li>Concrete Mathematics, section 1.3 - Graham, Knuth and Patashnik, the Josephus problem and the binary trick.</li>',
 '<li><a href="../fenwick-tree/index.html">Fenwick Trees</a> - finding the k-th person still in the circle in O(log n).</li>',
]
page('josephus/index.html', 'Josephus Problem', body, 'cores/josephus.js', demo_js, demo_html, 'joRun();', further)
