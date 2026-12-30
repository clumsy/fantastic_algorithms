import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A wheel reports its position through four contacts, each on or off.
Between position $7$, which is $0111$, and position $8$, which is $1000$,
all four have to switch at the same moment. They never quite do, and for
an instant the wheel may claim to be anywhere.</p>
<p>A Gray code avoids this. It orders all $n$-bit numbers so that
consecutive ones differ in exactly one bit. One bit flips per step, and a
misread is off by at most one position. Frank Gray patented the code in
1953 for exactly that, pulse code modulation in vacuum tubes. Rotary
encoders still use it, so do Karnaugh maps, error correction for digital
modulation and genetic algorithms, and its step rule is the solution of
the Tower of Hanoi. Enumerating subsets one element change at a time is
the algorithmic use. I like it because $i \oplus (i \gg 1)$, one xor and one
shift, is the whole construction.</p>

<h3 id="reflection">Reflection</h3>
<p>The <em>reflected</em> Gray code is built recursively. The $1$-bit
code is $0, 1$. To get $n + 1$ bits, write the $n$-bit code, then the same
list backwards, and put $0$ in front of the first half and $1$ in front of
the second. Within each half neighbours differ in one bit because the
$n$-bit code did; across the middle the two codes are equal apart from
the new front bit; and the last code differs from the first only in the
front bit too, so the code is cyclic. The direct formula is
$g(i) = i \oplus \lfloor i / 2 \rfloor$, and decoding takes the prefix xor
from the top bit down: $i = g \oplus (g \gg 1) \oplus (g \gg 2) \oplus \dots$.</p>
<p>For $i = 5$ that is $101 \oplus 010 = 111$, and for $i = 6$ it is
$110 \oplus 011 = 101$. In binary, two bits changed from $5$ to $6$. In
the Gray code only the middle one did.</p>
<img src="img/codes.svg" alt="the numbers 0 to 15 in binary and in Gray code side by side; binary changes up to four bits between neighbours, the Gray code always exactly one, marked in red; a dashed mirror line between 7 and 8 shows the second half reflects the first" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="the-bit-that-flips">The Bit That Flips, and Hanoi</h3>
<p>Going from $g(i - 1)$ to $g(i)$ flips the bit at the position of the
lowest set bit of $i$: bit $0$ every other step, bit $1$ every fourth, and
so on. That sequence, $0, 1, 0, 2, 0, 1, 0, 3, \dots$, is also which disc
moves in the optimal solution of the Tower of Hanoi. Disc $0$, the
smallest, moves every other step, always cycling the same way round the
pegs; every other move is then forced, since a larger disc has only one
legal destination. That gives $2^n - 1$ moves, the minimum. The tests
replay it for up to $12$ discs and check every move is legal.</p>
<p>For algorithms, the use is visiting all $2^n$ subsets of $n$ items with
one item added or removed per step, so that a sum, a product, a set of
constraints or any other incrementally maintained quantity costs $O(1)$
per subset instead of $O(n)$. Meet-in-the-middle and brute-force
searches over subsets use exactly this.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>gray(i) = i xor (i >> 1)
gray_inverse(g) { i <- 0; while g > 0 { i <- i xor g; g <- g >> 1 } return i }
flip(i) = the index of the lowest set bit of i          # the bit that changes at step i

all_subsets(items) {
  mask <- 0
  for i in 1 .. 2^n - 1 { b <- flip(i); toggle item b in mask; update the running quantity }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the Gray code and the Tower of Hanoi together: at each step
the code flips one bit (red), and the disc with that number moves.</p>
'''
demo_js = ESC + r'''

const GC_CODE = ['start: code 0, all discs on the first peg', 'step i: flip bit lowest-set-bit(i), move that disc', 'all 2^n - 1 steps: the tower has moved'];
let gcPlayer = null, gcN = 4;
function gcDraw(f) {
    const n = gcN, W = 480, bw = 26;
    let svg = '<svg viewBox="0 0 ' + W + ' 230" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the Gray code and the Tower of Hanoi">';
    const bits = gray(f.i).toString(2).padStart(n, '0');
    bits.split('').forEach((b, k) => { const bit = n - 1 - k, hot = f.i && bit === f.flip; svg += '<rect x="' + (240 - n * bw / 2 + k * bw) + '" y="8" width="' + (bw - 4) + '" height="30" fill="' + (b === '1' ? '#dde6ff' : 'none') + '" stroke="' + (hot ? 'red' : '#999999') + '" stroke-width="' + (hot ? 2.5 : 1) + '"/><text x="' + (240 - n * bw / 2 + k * bw + bw / 2 - 2) + '" y="29" text-anchor="middle" font-size="16"' + (hot ? ' fill="red"' : '') + '>' + b + '</text>'; });
    svg += '<text x="' + (240 + n * bw / 2 + 10) + '" y="29" font-size="12" fill="gray">step ' + f.i + '</text>';
    const PX = [90, 240, 390], base = 215, dh = Math.min(26, 150 / n);
    PX.forEach(x => svg += '<line x1="' + x + '" y1="' + (base - n * dh - 12) + '" x2="' + x + '" y2="' + base + '" stroke="#999999" stroke-width="3"/>');
    svg += '<line x1="20" y1="' + base + '" x2="460" y2="' + base + '" stroke="#999999" stroke-width="2"/>';
    f.pegs.forEach((p, k) => p.forEach((d, j) => { const w = 24 + d * (110 / Math.max(1, n - 1)); svg += '<rect x="' + (PX[k] - w / 2) + '" y="' + (base - (j + 1) * dh) + '" width="' + w + '" height="' + (dh - 2) + '" rx="3" fill="' + (f.i && d === f.flip ? '#f4b6b6' : '#dddddd') + '" stroke="' + (f.i && d === f.flip ? 'red' : 'black') + '"/>'; }));
    return svg + '</svg>';
}
// the question before a step (player.js)
function gcAsk(f, g) {
    const c = Player.choices(g.flip, [0, 1, 2].filter(d => d < gcN), d => 'disc ' + d);
    return c && { ...c, q: 'Step ' + g.i + ' is ' + g.i.toString(2) + ' in binary. Which disc moves?', why: 'Count the zeros at the end of ' + g.i.toString(2) + '.' };
}

function gcRun() {
    gcN = +document.getElementById('gcn').value;
    const { moves } = hanoi(gcN), pegs = [Array.from({ length: gcN }, (_, k) => gcN - 1 - k), [], []];
    const frames = [{ line: 0, i: 0, flip: -1, pegs: pegs.map(p => p.slice()), note: 'code ' + '0'.repeat(gcN) + '; ' + gcN + ' discs, numbered 0 (smallest) to ' + (gcN - 1) }];
    moves.forEach(([d, f, t], k) => {
        pegs[t].push(pegs[f].pop());
        frames.push({ line: k === moves.length - 1 ? 2 : 1, i: k + 1, flip: d, pegs: pegs.map(p => p.slice()), note: 'step ' + (k + 1) + ' = ' + (k + 1).toString(2) + ' in binary: its lowest set bit is ' + d + ', so bit ' + d + ' flips and disc ' + d + ' moves from peg ' + (f + 1) + ' to peg ' + (t + 1) + (k === moves.length - 1 ? '; done in ' + moves.length + ' = 2^' + gcN + ' - 1 moves' : '') });
    });
    if (!gcPlayer) gcPlayer = new Player(document.getElementById('gcplayer'), { code: GC_CODE, frames: [], draw: gcDraw, ask: gcAsk });
    gcPlayer.load(frames);
    gcPlayer.go(0);
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>bits and discs <select id="gcn" onchange="gcRun()"><option>3</option><option selected>4</option><option>5</option><option>6</option></select></label>
  <div id="gcplayer"></div>
</div>'''
further = [
 '<li>Pulse Code Communication - Frank Gray, US patent 2,632,058 (1953).</li>',
 '<li>The Art of Computer Programming, Volume 4A, section 7.2.1.1 - Knuth, generating all n-tuples, Gray codes and their relatives.</li>',
]
page('gray-code/index.html', 'Gray Codes', body, 'cores/gray-code.js', demo_js, demo_html, 'gcRun();', further)
