import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two heaps of equal size lie on a table. You and I take turns, each time
removing as many stones as we like from one heap, and whoever takes the
last stone wins. If you start, you have already lost: whatever you take
from one heap, I take from the other.</p>
<p>This is Nim. With any number of heaps there is still such a balance,
only it is harder to see. Nim and the Sprague-Grundy theorem solve a
whole family of two-player games exactly.</p>
<p>Bouton showed in 1901 that the player to move loses exactly
when the bitwise xor of the heap sizes is $0$, and that otherwise a
winning move is easy to find. Sprague (1935) and Grundy (1939) then
proved that every <em>impartial</em> game, where both players have the
same moves and the player who cannot move loses, behaves like a single
Nim heap of some size, its <em>Grundy value</em>.</p>
<p>Games played side by
side, where each turn you move in one of them, combine by xor. So
games of taking stones, splitting heaps or moving tokens on a graph all
reduce to computing small numbers. Combinatorial game theory grew out of
this, and puzzles in programming contests often hide a Nim inside.</p>
<p>I
like it because winning a game becomes adding numbers in binary without
carries.</p>

<h3 id="nim">Nim</h3>
<p>Call a position a <em>P-position</em> if the previous player, the one
who just moved, wins with best play, and an <em>N-position</em> if the
next player does. The empty position is a P-position. A position is an
N-position exactly when some move leads to a P-position. Bouton's
theorem: a Nim position is a P-position exactly when
$h_1 \oplus h_2 \oplus \dots \oplus h_k = 0$.</p>
<p>Two facts prove it. From xor $0$, every move changes one heap and so
changes the xor to something nonzero. From xor $x \ne 0$, take the
highest bit of $x$; some heap $h_i$ has that bit set, and $h_i \oplus x$
is smaller than $h_i$ (that bit is cleared, higher bits unchanged). So
reducing heap $i$ to $h_i \oplus x$ is a legal move, and it makes the xor
$0$. For $3, 5, 7$ the xor is $1$, and $3 \oplus 1 = 2$, so take one
stone from the heap of $3$. The player facing xor $0$ can never reach the final position, whose
xor is also $0$, by their own move; the other player always can. For
heaps $3, 5, 7$:</p>
<img src="img/nim.svg" alt="Nim heaps of 3, 5 and 7 stones with their binary forms 011, 101, 111; the xor is 001, and the winning move removes one stone from the heap of 3; below, the grundy values of the game where a move removes 1, 3 or 4 stones, 0 1 0 1 2 3 2 repeating" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="grundy-values">Grundy Values</h3>
<p>For any impartial game, define the Grundy value of a position as
$$g(p) = \operatorname{mex}\{\, g(q) : p \to q \text{ is a move} \,\},$$
where $\operatorname{mex}$ is the smallest non-negative integer not in the
set. A position with no moves has $g = 0$. A Nim heap of size $h$ has
$g = h$, since its moves reach exactly the sizes $0, \dots, h - 1$. The
Sprague-Grundy theorem says that a position behaves exactly like a Nim
heap of size $g(p)$: from it you can move to positions of every smaller
value, like reducing a heap, and any move to a larger value can be
answered by moving back down. In particular $p$ is a P-position exactly
when $g(p) = 0$.</p>
<p>The useful part is sums. If a game consists of several independent
games and each turn moves in one of them, the Grundy value of the whole
is the xor of the parts, the same argument as for Nim heaps. In the
subtraction game where a move takes $1$, $3$ or $4$ stones from a heap,
heap sizes have Grundy values $0, 1, 0, 1, 2, 3, 2$ repeating with period
$7$, so a position with several heaps is lost exactly when the xor of
those values is $0$. In Kayles, where a move knocks down one pin or two
adjacent pins from a row, and so may split a row in two, a row of $n$
pins has value $\operatorname{mex}$ over the ways of splitting of the xor
of the two pieces; those values become periodic with period $12$ from
$n = 71$ on. The tests check every claim here against brute-force
search of the game.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>grundy(p) {                        # memoised over positions
  return mex { grundy(q) : q a move from p }
}

nim_move(h[1..k]) {
  x <- h[1] xor ... xor h[k]
  if x = 0: every move loses against best play
  pick i with (h[i] xor x) < h[i]; reduce heap i to h[i] xor x
}

sum of games: grundy = xor of the parts' grundy values
</code></pre>

<h3 id="demo">Demo</h3>
<p>Play Nim against the computer: click a stone to take it and every
stone to its right in that heap. The binary table shows the xor; the
computer always moves to xor $0$ when it can. Below, compute Grundy values
for any subtraction set.</p>
'''
demo_js = ESC + r'''

let sgHeaps = [3, 5, 7], sgOver = false;
function sgDraw(msg) {
    const n = sgHeaps.length, W = 480, x = nimSum(sgHeaps), bits = Math.max(3, Math.max(...sgHeaps, 1).toString(2).length);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (n * 34 + 60) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the heaps; click a stone to take it and those to its right">';
    sgHeaps.forEach((h, k) => {
        const y = 22 + k * 34;
        for (let j = 0; j < h; j++) svg += '<circle data-h="' + k + '" data-j="' + j + '" cx="' + (30 + j * 21) + '" cy="' + y + '" r="8" fill="#999999" stroke="black" style="cursor: pointer;"/>';
        svg += '<text x="' + 270 + '" y="' + (y + 5) + '" text-anchor="end" font-size="15">' + h + '</text>';
        h.toString(2).padStart(bits, '0').split('').forEach((b, i) => svg += '<text x="' + (295 + i * 22) + '" y="' + (y + 5) + '" text-anchor="middle" font-size="15">' + b + '</text>');
    });
    const yx = 22 + n * 34;
    svg += '<line x1="283" y1="' + (yx - 14) + '" x2="' + (295 + bits * 22) + '" y2="' + (yx - 14) + '" stroke="#999999"/><text x="270" y="' + (yx + 5) + '" text-anchor="end" font-size="13" fill="gray">xor</text>';
    x.toString(2).padStart(bits, '0').split('').forEach((b, i) => svg += '<text x="' + (295 + i * 22) + '" y="' + (yx + 5) + '" text-anchor="middle" font-size="15" fill="' + (b === '1' ? 'red' : 'gray') + '">' + b + '</text>');
    document.getElementById('sgfig').innerHTML = svg + '</svg>';
    document.getElementById('sgnote').textContent = msg + ' Xor ' + x + (x ? ': the player to move can win.' : ': the player to move loses against best play.');
}
function sgNew() {
    const k = 3 + Math.floor(Math.random() * 2);
    sgHeaps = Array.from({ length: k }, () => 1 + Math.floor(Math.random() * 9)); sgOver = false;
    sgDraw('Your move.');
}
function sgClick(ev) {
    const t = ev.target; if (!t.dataset || t.dataset.h === undefined || sgOver) return;
    const k = +t.dataset.h, j = +t.dataset.j, took = sgHeaps[k] - j;
    sgHeaps[k] = j;
    if (sgHeaps.every(h => !h)) { sgOver = true; sgDraw('You took ' + took + ' from heap ' + (k + 1) + ' and the last stone: you win.'); return; }
    let mv = nimMove(sgHeaps), how = 'moves to xor 0';
    if (!mv) { const i = sgHeaps.findIndex(h => h > 0); mv = [i, sgHeaps[i] - 1]; how = 'cannot reach xor 0 and takes one stone, hoping you slip'; }
    const ct = sgHeaps[mv[0]] - mv[1]; sgHeaps[mv[0]] = mv[1];
    if (sgHeaps.every(h => !h)) { sgOver = true; sgDraw('You took ' + took + ' from heap ' + (k + 1) + '; the computer took the last stone and wins.'); return; }
    sgDraw('You took ' + took + ' from heap ' + (k + 1) + '. The computer ' + how + ': it took ' + ct + ' from heap ' + (mv[0] + 1) + '. Your move.');
}
function sgTable() {
    const out = document.getElementById('sgtab');
    const S = document.getElementById('sgs').value.split(/[\s,]+/).filter(Boolean).map(Number);
    if (!S.length || S.some(s => !Number.isInteger(s) || s < 1 || s > 50)) { out.innerHTML = '<p style="color: red;">a set of move sizes from 1 to 50</p>'; return; }
    const g = subtractionGrundy(S, 60);
    let period = 0;
    for (let p = 1; p <= 30 && !period; p++) if (g.slice(20).every((v, i) => v === g[20 + i - p])) period = p;
    out.innerHTML = '<p class="sgrow">' + g.map((v, n) => '<span title="' + n + ' stones"' + (v ? '' : ' style="color: red;"') + '>' + v + '</span>').join(' ') + '</p><p>Grundy values for 0 to 60 stones with moves {' + S.join(', ') + '}; the zeros (red) are the losing heap sizes' + (period ? '; from 20 on they repeat with period ' + period : '') + '.</p>';
}
function sgInit() { document.getElementById('sgfig').addEventListener('click', sgClick); sgDraw('Your move.'); sgTable(); }
'''
demo_html = r'''
<style>.sgrow { font-family: var(--mono, monospace); font-size: 0.75em; overflow-wrap: anywhere; }</style>
<div id="demo">
  <button onClick="sgNew()">New heaps</button>
  <div id="sgfig"></div>
  <p id="sgnote"></p>
  <p><label>subtraction set <input id="sgs" value="1, 3, 4" size="12" onchange="sgTable()" /></label> <button onClick="sgTable()">Grundy values</button></p>
  <div id="sgtab"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.2307/1967631">Nim, a Game with a Complete Mathematical Theory</a> - Bouton (1901).</li>',
 '<li>Winning Ways for Your Mathematical Plays - Berlekamp, Conway and Guy (1982), the classic on combinatorial games.</li>',
]
page('sprague-grundy/index.html', 'Nim and the Sprague-Grundy Theorem', body, 'cores/sprague-grundy.js', demo_js, demo_html, 'sgInit();', further)
