import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>One taxi firm takes nothing to get in and $2$ for each kilometre. Another takes $6$ for any ride in town. For a short ride you call the first, for a long one the second. And a third firm takes $4$ to get in and $1$ for each kilometre. When do you call that one?</p>
<p>Never. Whatever the distance is, one of the other two is cheaper. You can cross it off your list for good.</p>
<p>With a hundred firms it is just the same. Most are never the cheapest. The rest take turns, one for the short rides, then the next, and so on. If you keep only these, in the right order, you find the cheapest one with a few looks.</p>
<p>This helps in places where nobody would think of taxis. When goods are packed into lorries, when a machine has to be set up again for each batch, or when a frog wants to cross a river.</p>
<p>I like it because you throw things away without fear. Who is beaten now will always be beaten.</p>

<h3 id="the-lower-envelope">Three Firms</h3>
<p>Write down what each firm takes for a few distances:</p>
<table class="steps">
<thead><tr><th>kilometres</th><th>first, 2 each</th><th>second, 4 and 1 each</th><th>third, 6</th></tr></thead>
<tbody>
<tr><td>1</td><td class="result">2</td><td>5</td><td>6</td></tr>
<tr><td>2</td><td class="result">4</td><td>6</td><td>6</td></tr>
<tr><td>3</td><td class="result">6</td><td>7</td><td class="result">6</td></tr>
<tr><td>4</td><td>8</td><td>8</td><td class="result">6</td></tr>
<tr><td>5</td><td>10</td><td>9</td><td class="result">6</td></tr>
</tbody>
</table>
<p>You don't have to look at every distance. Look where the first and the third are equally good. That is at $3$ kilometres, and both take $6$. The second takes $7$ there. For shorter rides the first is cheaper still, and for longer ones the third. So the second has no chance anywhere.</p>
<p>In a picture each firm is a straight line. The steeper it is, the more a kilometre costs. The blue way along the bottom is what you really pay:</p>
<img src="img/envelope.svg" alt="seven lines for seven taxi firms, price upwards and kilometres to the right; five of them form a bent blue line along the bottom, two dashed ones lie above it everywhere; a red line at 5 kilometres meets the blue one at a single point"/>
<p>Five of the seven firms are on it, and the two dashed ones never are. <b>From left to right the lines get flatter and flatter.</b> So you can keep the firms in this order.</p>

<h3 id="a-new-firm">A New Firm</h3>
<p>Now a new firm comes, and it takes less for each kilometre than all the others. It will be the best one for very long rides. So it goes to the end of the list.</p>
<p>But perhaps it makes the last one useless. From which distance on is the last one the cheapest? And from which distance does the new one beat the firm <em>before</em> the last? If that comes earlier, the last one is never needed. Cross it off, and ask the same about the next.</p>
<p>Each firm is put on the list once and crossed off at most once. So with a million firms this is hardly any work. And to find the cheapest for a certain distance, open the list in the middle and see if you have to go to the left or to the right. That is about twenty looks.</p>

<h3 id="the-frog">The Frog</h3>
<p>And now the frog. Stones lie in a river, and each is higher than the one before. A jump costs the square of the height that he climbs, and $4$ more for each jump. Many small jumps cost the $4$ very often, and large ones cost a lot because of the square. What is the cheapest way to the last stone?</p>
<p>The stones have the heights $1, 2, 4$ and $5$. For each stone he asks all earlier ones, "how much is it if I come from you?" To the last stone, with height $5$, it is like this:</p>
<table class="steps">
<thead><tr><th>from the stone</th><th>to get there</th><th>climb</th><th>jump</th><th>together</th></tr></thead>
<tbody>
<tr><td>1</td><td>0</td><td>4 · 4 = 16</td><td>4</td><td>20</td></tr>
<tr><td>2</td><td>5</td><td>3 · 3 = 9</td><td>4</td><td class="result">18</td></tr>
<tr><td>4</td><td>13</td><td>1 · 1 = 1</td><td>4</td><td class="result">18</td></tr>
</tbody>
</table>
<p>With a thousand stones he would have to ask nearly half a million times. But look at the square. If the height here is $h$ and the stone he comes from has $2$, the climb is</p>
<p>$$(h - 2)^2 = h^2 - 4h + 4$$</p>
<p>The $h^2$ is the same for all stones, whichever he comes from. Leave it out. What remains is $4 - 4h$, and that is a straight line. <b>So each earlier stone is a taxi firm.</b> It has a price to get in and a price for each unit of height. The frog only wants to know which one is the cheapest at his height.</p>
<p>And since the stones get higher and higher, the prices for each unit get lower and lower. So each new firm goes to the end of the list, as above.</p>

<h3 id="lines-in-any-order">Which One to Take</h3>
<p>The trick needs two things. Straight lines, and an order:</p>
<ul>
<li><b>The lines come in order of steepness.</b> Take this.</li>
<li><b>They come in any order.</b> Then a new one may belong in the middle, and a simple list isn't enough. See <a href="../li-chao-tree/index.html">Li Chao trees</a>.</li>
<li><b>They aren't lines,</b> but the best place never moves back. See <a href="../divide-and-conquer-dp/index.html">the post boxes</a>.</li>
<li><b>Only a few dozen.</b> Then try them all. That is faster than any trick.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Cheapest or dearest?</b> If you look for the largest value, the picture stands on its head. Put a minus in front of everything, or turn all comparisons round.</p>
<p><b>Two firms with the same price for a kilometre.</b> Only the one that is cheaper to get in counts. If you forget this, you divide by zero.</p>
<p><b>Don't divide at all.</b> To compare where lines meet, multiply crosswise. Then whole numbers stay whole. But they get large, and may not fit into $64$ bits.</p>
<p><b>What depends on what?</b> The hard part is to see the taxi firm in your own task. Multiply everything out. Sort into what depends only on where you are, only on where you come from, and on both. The last part must be a product of two numbers.</p>
<p>In books the blue way is the lower envelope. If you draw each line as a point, it becomes a <a href="../convex-hull/index.html">convex hull</a>, and that is where the name comes from.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># a firm: price for a kilometre, price to get in
add(new) {                  # cheaper per km than all
  while the list has two or more {
    last, before <- the last two
    if new beats before not later than last does:
      cross off last
    else: stop
  }
  put new at the end
}

cheapest(km) {
  open the list in the middle:
    is the next firm cheaper at km?
    yes: go right,  no: go left
}

frog(h, jump) {
  cost[0] <- 0
  add(-2 * h[0] per km, h[0]^2 to get in)
  for i in 1 .. n - 1 {
    cost[i] <- cheapest(h[i]) + h[i]^2 + jump
    add(-2 * h[i], cost[i] + h[i]^2)
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Help the frog across, stone by stone. In the upper picture each curve is one earlier stone and what it would cost to come from there. The lowest one counts, in blue. Curves of stones that have been crossed off are dashed. Below you see his way. What does he do if each jump costs $300$?</p>
'''
demo_js = ESC + r'''

const CH_CODE = ['the first stone costs nothing', 'which earlier stone is cheapest at this height?', 'that price, the square of the height and the jump', 'this stone joins the list, and useless ones are crossed off', 'he is across'];
let chPlayer = null, chH = null, chC = 0;
function chDraw(f) {
    const h = chH, n = h.length, W = 480, L = 30, R = 460, T = 14, B = 190;
    const x0 = h[0], x1 = h[n - 1], X = x => L + (x - x0) / (x1 - x0) * (R - L);
    const known = f.dp.filter(v => v !== null), top = Math.max(...known, 1) * 1.4 + chC, Y = y => B - Math.min(y, top) / top * (B - T);
    let svg = '<svg viewBox="0 0 ' + W + ' 296" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the cost parabolas, their envelope and the stones">';
    svg += '<line x1="' + L + '" y1="' + B + '" x2="' + R + '" y2="' + B + '" stroke="#999999"/>';
    const xs = Array.from({ length: 121 }, (_, k) => x0 + (x1 - x0) * k / 120), env = xs.map(() => Infinity);
    for (let j = 0; j < n; j++) if (f.dp[j] !== null) {
        const ys = xs.map(x => f.dp[j] + (x - h[j]) ** 2);
        ys.forEach((y, k) => env[k] = Math.min(env[k], y));
        svg += '<path d="M' + xs.map((x, k) => X(x).toFixed(1) + ',' + Y(ys[k]).toFixed(1)).join(' L') + '" fill="none" stroke="#999999" stroke-width="0.9"' + (f.alive.includes(j) ? '' : ' stroke-dasharray="3,3"') + '/>';
    }
    svg += '<path d="M' + xs.map((x, k) => X(x).toFixed(1) + ',' + Y(env[k]).toFixed(1)).join(' L') + '" fill="none" stroke="blue" stroke-width="2.2"/>';
    if (f.q !== null) {
        svg += '<line x1="' + X(h[f.q]) + '" y1="' + T + '" x2="' + X(h[f.q]) + '" y2="' + B + '" stroke="red" stroke-dasharray="4,3"/>';
        svg += '<circle cx="' + X(h[f.q]) + '" cy="' + Y(f.dp[f.q] !== null ? f.dp[f.q] - chC : env[0]) + '" r="4" fill="red"/>';
    }
    // the stones and the route
    const SY = 250, route = [];
    for (let v = f.at; v > 0 && f.par[v] !== null; v = f.par[v]) route.push([f.par[v], v]);
    route.forEach(([a, b]) => svg += '<path d="M' + X(h[a]) + ',' + SY + ' Q' + ((X(h[a]) + X(h[b])) / 2) + ',' + (SY - 22 - (X(h[b]) - X(h[a])) / 8) + ' ' + X(h[b]) + ',' + SY + '" fill="none" stroke="red" stroke-width="1.5"/>');
    h.forEach((x, j) => svg += '<rect x="' + (X(x) - 4) + '" y="' + SY + '" width="8" height="8" fill="' + (f.dp[j] !== null ? '#999999' : 'white') + '" stroke="black"/>' + (f.dp[j] !== null ? '<text x="' + X(x) + '" y="' + (SY + 20 + 11 * (j % 2)) + '" text-anchor="middle" font-size="10" fill="gray">' + f.dp[j] + '</text>' : ''));
    return svg + '</svg>';
}
function chLoad(h, C) {
    chH = h; chC = C;
    const n = h.length, dp = new Array(n).fill(null), par = new Array(n).fill(null), H = new LineHull(), owner = [];
    const alive = () => H.m.map((m, k) => owner.find(j => -2 * h[j] === m && dp[j] + h[j] * h[j] === H.c[k]));
    const frames = [];
    dp[0] = 0; H.add(-2 * h[0], h[0] * h[0]); owner.push(0);
    frames.push({ line: 0, dp: dp.slice(), par: par.slice(), alive: alive(), q: null, at: 0, note: 'stone 0 costs nothing, and it is the first on the list' });
    for (let i = 1; i < n; i++) {
        const best = H.query(h[i]);
        dp[i] = best + h[i] * h[i] + C;
        for (let j = 0; j < i; j++) if (dp[j] + (h[i] - h[j]) ** 2 + C === dp[i]) { par[i] = j; break; }
        frames.push({ line: 2, dp: dp.slice(), par: par.slice(), alive: alive(), q: i, at: i, note: 'to stone ' + i + ' he comes best from stone ' + par[i] + ': ' + dp[par[i]] + ' to get there, ' + ((h[i] - h[par[i]]) ** 2) + ' to climb and ' + C + ' for the jump make ' + dp[i] });
        const before = H.m.length;
        H.add(-2 * h[i], dp[i] + h[i] * h[i]); owner.push(i);
        const popped = before + 1 - H.m.length;
        frames.push({ line: 3, dp: dp.slice(), par: par.slice(), alive: alive(), q: null, at: i, note: 'stone ' + i + ' joins the list' + (popped ? ', and ' + popped + (popped > 1 ? ' are' : ' is') + ' crossed off' : '') + '; now ' + H.m.length + (H.m.length === 1 ? ' is' : ' are') + ' on it' });
    }
    const last = frames[frames.length - 1];
    frames.push({ ...last, line: 4, note: 'he gets across for ' + dp[n - 1] + ' with ' + (() => { let k = 0; for (let v = n - 1; v > 0; v = par[v]) k++; return k; })() + ' jumps; asking every stone gives ' + (frogQuadratic(h, C) === dp[n - 1] ? 'the same' : frogQuadratic(h, C) + ' (!)') });
    if (!chPlayer) chPlayer = new Player(document.getElementById('chplayer'), { code: CH_CODE, frames: [], draw: chDraw });
    chPlayer.load(frames);
    chPlayer.go(1e9);
}
function chRandom() {
    const C = +document.getElementById('chc').value, h = [0];
    for (let i = 1; i < 12; i++) h.push(h[i - 1] + 2 + Math.floor(Math.random() * 8));
    chLoad(h, C);
}
function chGrowth() {
    growthChart(document.getElementById('chgrowth'), { sizes: [1000, 4000, 16000],
        make: n => { const h = [0]; for (let i = 1; i < n; i++) h.push(h[i - 1] + 1 + Math.floor(Math.random() * 20)); return h; },
        methods: [{ name: 'convex hull trick', run: h => frogHull(h, 5000), order: n => n * Math.log2(n) },
                  { name: 'O(n^2) DP', run: h => frogQuadratic(h, 5000), order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <label>each jump costs <select id="chc" onchange="chRandom()"><option>10</option><option selected>60</option><option>300</option></select></label>
  <button onClick="chRandom()">Other stones</button>
  <div id="chplayer"></div>
  <div id="chgrowth"></div>
</div>'''
further = [
 '<li><a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a> - the patterns this trick speeds up.</li>',
 '<li><a href="../convex-hull/index.html">Convex Hull by Monotone Chain</a> - the monotone chain that the stack of lines mirrors.</li>',
 '<li><a href="../segment-tree/index.html">Segment Trees with Lazy Propagation</a> - the tree a Li Chao tree is built on.</li>',
]
page('convex-hull-trick/index.html', 'Convex Hull Trick', body, 'cores/convex-hull-trick.js', demo_js, demo_html, 'chRandom(); chGrowth();', further)
