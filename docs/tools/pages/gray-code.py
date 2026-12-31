import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A knob on a radio has to tell the electronics how far it has been turned. On its axle sits a wheel with black and white stripes, and small lamps shine on it. Black means $1$ and white means $0$. From the ones and zeros the radio works out the position.</p>
<p>That goes well until you come from position $3$ to $4$. In ordinary counting that is from $011$ to $100$. All three lamps have to change at the same moment. They never quite do. For an instant it may say $111$, and the radio thinks you are at $7$. It crackles.</p>
<p>So you want to count differently. From each position to the next only <em>one</em> lamp may change. Then nothing can go wrong. At worst it says the old position a moment too long.</p>
<p>Such a way of counting exists, and it is nearly free. There are wheels like that in robots, wind turbines and car steering.</p>
<p>I like it because the same rule also solves an old puzzle with discs.</p>

<h3 id="reflection">Three Lamps</h3>
<p>Here are the eight positions, once in ordinary counting and once in the new way:</p>
<table class="steps">
<thead><tr><th>position</th><th>ordinary</th><th>lamps that change</th><th>new</th><th>lamps that change</th></tr></thead>
<tbody>
<tr><td>0</td><td>000</td><td></td><td>000</td><td></td></tr>
<tr><td>1</td><td>001</td><td>1</td><td>001</td><td class="result">1</td></tr>
<tr><td>2</td><td>010</td><td>2</td><td>011</td><td class="result">1</td></tr>
<tr><td>3</td><td>011</td><td>1</td><td>010</td><td class="result">1</td></tr>
<tr><td>4</td><td>100</td><td>3</td><td>110</td><td class="result">1</td></tr>
<tr><td>5</td><td>101</td><td>1</td><td>111</td><td class="result">1</td></tr>
<tr><td>6</td><td>110</td><td>2</td><td>101</td><td class="result">1</td></tr>
<tr><td>7</td><td>111</td><td>1</td><td>100</td><td class="result">1</td></tr>
</tbody>
</table>
<p>How do you find the new list? With one lamp it is easy, $0, 1$. For two lamps <b>write the list down, then once more backwards, and put a $0$ in front of the first half and a $1$ in front of the second.</b> That gives $00, 01, 11, 10$. For three lamps do the same again.</p>
<p>Within each half only one lamp changes, because it was like that before. And in the middle? There the list and its mirror image meet, so the same number stands twice. Only the new lamp in front changes.</p>
<p>From the last to the first it is only one lamp too. That is important, because a wheel goes round:</p>
<img src="img/codes.svg" alt="two wheels with three rings each and eight positions; left in ordinary counting, where at some borders several rings change at once; right in the new way, where at each border just one ring changes"/>

<h3 id="formula">Without a List</h3>
<p>For a wheel with twelve lamps you don't want to write down $4{,}096$ lines. You can work out each one directly. Take the ordinary number and move it one place to the right. Then compare both, place by place. If they are different, write $1$, otherwise $0$:</p>
<table class="steps">
<tbody>
<tr><td>ordinary, for 5</td><td>1</td><td>0</td><td>1</td></tr>
<tr><td>one place to the right</td><td></td><td>1</td><td>0</td></tr>
<tr><td>new</td><td class="result">1</td><td class="result">1</td><td class="result">1</td></tr>
</tbody>
</table>
<p>So each lamp says whether two neighbouring places are different. For the way back go from left to right and count the ones. If you have had an odd number of them so far, the place is $1$. For $111$ that gives $1, 0, 1$ again.</p>

<h3 id="the-bit-that-flips">The Tower of Hanoi</h3>
<p>Which lamp changes at which step? Number them from the right. It is $1, 2, 1, 3, 1, 2, 1$. The first changes every second time, the second every fourth time, and so on.</p>
<p>Now to the puzzle. Three discs lie on a peg, the largest at the bottom. You may move one at a time to one of the other pegs, but never put a larger one on a smaller one. How do you get the tower across? The shortest way has seven moves. The smallest disc moves first, then the middle one, then the smallest, then the largest. In numbers that is $1, 2, 1, 3, 1, 2, 1$. It is the same row.</p>
<p>So the lamps tell you which disc has its turn. In the demo you see both together.</p>

<h3 id="subsets">All Groups, One After the Other</h3>
<p>There is a third use. You have a few numbers and want the sum of every possible group. If you take the groups in this order, each differs from the one before by a single number. So you add one or take one away, and you have the next sum. You never have to begin again.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you count for:</p>
<ul>
<li><b>Something mechanical is read off, or only one thing may change at a time.</b> Take this.</li>
<li><b>You want to calculate.</b> Then stay with ordinary numbers. Nobody can add in the new way.</li>
<li><b>Go through all groups, and the sum of each is needed.</b> Take this too.</li>
<li><b>Every arrangement, not every group.</b> Then see <a href="../next-permutation/index.html">the next arrangement</a>.</li>
<li><b>All codes in as few keys as possible.</b> That is something else. See <a href="../de-bruijn/index.html">a door with two buttons</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>The number of positions should be a power of two.</b> If you need ten and take the first ten of sixteen, it doesn't fit together any more where the wheel closes. Take ten from the middle, then it does.</p>
<p><b>Only neighbours are safe.</b> If the knob is turned so fast that a position is missed, the code can't help.</p>
<p><b>Reading them wrongly.</b> $110$ means $4$ here and not $6$. If somebody forgets to convert it, everything looks almost right.</p>
<p>Frank Gray patented it in 1953 for sending speech over a wire. The row with the discs is older. Édouard Lucas brought out the puzzle in 1883.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>new_code(i) {                # from an ordinary number
  return i xor (i moved one place to the right)
}

ordinary(g) {                 # and back
  i <- 0
  while g > 0 {
    i <- i xor g
    g <- g moved one place to the right
  }
  return i
}

lamp_that_changes(step) {     # counted from the right
  return 1 + the zeros at the end of step in binary
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>With each step one lamp changes, and the disc with the same number moves. Before each step, guess which one it is. The rule is short. Write the number of the step in ones and zeros and count the zeros at the end.</p>
'''
demo_js = ESC + r'''

const GC_CODE = ['all lamps are off, and the discs lie on the first peg', 'count the zeros at the end of the step, and one more', 'the tower stands on another peg'];
let gcPlayer = null, gcN = 4;
function gcDraw(f) {
    const n = gcN, W = 480, bw = 26;
    let svg = '<svg viewBox="0 0 ' + W + ' 230" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the lamps and the Tower of Hanoi">';
    const bits = gray(f.i).toString(2).padStart(n, '0');
    bits.split('').forEach((b, k) => { const bit = n - 1 - k, hot = f.i && bit === f.flip; svg += '<rect x="' + (240 - n * bw / 2 + k * bw) + '" y="8" width="' + (bw - 4) + '" height="30" fill="' + (b === '1' ? '#dde6ff' : 'none') + '" stroke="' + (hot ? 'darkorange' : '#999999') + '" stroke-width="' + (hot ? 2.5 : 1) + '"/><text x="' + (240 - n * bw / 2 + k * bw + bw / 2 - 2) + '" y="29" text-anchor="middle" font-size="16"' + (hot ? ' fill="darkorange"' : '') + '>' + b + '</text>'; });
    svg += '<text x="' + (240 + n * bw / 2 + 10) + '" y="29" font-size="12" fill="gray">step ' + f.i + '</text>';
    const PX = [90, 240, 390], base = 215, dh = Math.min(26, 150 / n);
    PX.forEach(x => svg += '<line x1="' + x + '" y1="' + (base - n * dh - 12) + '" x2="' + x + '" y2="' + base + '" stroke="#999999" stroke-width="3"/>');
    svg += '<line x1="20" y1="' + base + '" x2="460" y2="' + base + '" stroke="#999999" stroke-width="2"/>';
    f.pegs.forEach((p, k) => p.forEach((d, j) => { const w = 24 + d * (110 / Math.max(1, n - 1)); svg += '<rect x="' + (PX[k] - w / 2) + '" y="' + (base - (j + 1) * dh) + '" width="' + w + '" height="' + (dh - 2) + '" rx="3" fill="' + (f.i && d === f.flip ? '#ffe2d9' : '#dddddd') + '" stroke="' + (f.i && d === f.flip ? 'darkorange' : 'black') + '"/>'; }));
    return svg + '</svg>';
}
// the question before a step (player.js)
function gcAsk(f, g) {
    const c = Player.choices(g.flip, [0, 1, 2].filter(d => d < gcN), d => 'disc ' + (d + 1));
    return c && { ...c, q: 'Step ' + g.i + ' is ' + g.i.toString(2) + ' in binary. Which disc moves?', why: 'Count the zeros at the end of ' + g.i.toString(2) + ', and one more.' };
}

function gcRun() {
    gcN = +document.getElementById('gcn').value;
    const { moves } = hanoi(gcN), pegs = [Array.from({ length: gcN }, (_, k) => gcN - 1 - k), [], []];
    const frames = [{ line: 0, i: 0, flip: -1, pegs: pegs.map(p => p.slice()), note: 'All lamps are off. There are ' + gcN + ' discs, and disc 1 is the smallest.' }];
    moves.forEach(([d, f, t], k) => {
        pegs[t].push(pegs[f].pop());
        frames.push({ line: k === moves.length - 1 ? 2 : 1, i: k + 1, flip: d, pegs: pegs.map(p => p.slice()), note: 'Step ' + (k + 1) + ' is ' + (k + 1).toString(2) + ', with ' + (d === 0 ? 'no zero' : d === 1 ? '1 zero' : d + ' zeros') + ' at the end. So lamp ' + (d + 1) + ' changes, and disc ' + (d + 1) + ' goes from peg ' + (f + 1) + ' to peg ' + (t + 1) + '.' + (k === moves.length - 1 ? ' Done in ' + moves.length + ' moves.' : '') });
    });
    if (!gcPlayer) gcPlayer = new Player(document.getElementById('gcplayer'), { code: GC_CODE, frames: [], draw: gcDraw, ask: gcAsk });
    gcPlayer.load(frames);
    gcPlayer.go(0);
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>lamps and discs <select id="gcn" onchange="gcRun()"><option selected>3</option><option>4</option><option>5</option><option>6</option></select></label>
  <div id="gcplayer"></div>
</div>'''
further = [
 '<li>Pulse Code Communication - Frank Gray, US patent 2,632,058 (1953).</li>',
 '<li>The Art of Computer Programming, Volume 4A, section 7.2.1.1 - Knuth, generating all n-tuples, Gray codes and their relatives.</li>',
]
page('gray-code/index.html', 'Gray Codes', body, 'cores/gray-code.js', demo_js, demo_html, 'gcRun();', further)
