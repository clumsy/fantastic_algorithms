import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two piles of stones lie on the table, five in each. We take turns. Whoever's turn it is takes as many as they like, but <b>only from one pile</b>. Whoever takes the last stone wins.</p>
<p>If you begin, you have already lost. If you take two on the left, I take two on the right. Whatever you do, I do the same on the other side. So after me both piles are always equal, and in the end I take the last stone.</p>
<p>And with three piles? You can't just copy there. But there is still something you can <em>make even</em>, and whoever knows it wins nearly always.</p>
<p>It gets even better. The same trick works for a great many other games, as long as both players may do the same things. For each pile you only need a number.</p>
<p>I like it because you can win a bet with it. You need twelve matches and a little practice.</p>

<h3 id="nim">Three, Four and Five</h3>
<p>Now there are three piles, and it is your turn. Take each pile apart in your mind, into <b>a four, a two and a one</b>. Each of them at most once. A pile of three is a two and a one, and a pile of five is a four and a one:</p>
<table class="steps">
<thead><tr><th>pile</th><th>four</th><th>two</th><th>one</th></tr></thead>
<tbody>
<tr><td>3</td><td></td><td class="result">2</td><td>1</td></tr>
<tr><td>4</td><td>4</td><td></td><td></td></tr>
<tr><td>5</td><td>4</td><td></td><td>1</td></tr>
<tr><td>how many</td><td>2</td><td class="result">1</td><td>2</td></tr>
</tbody>
</table>
<p>There are two fours, and two ones. Only the two is alone. So take it away, that is two stones from the first pile:</p>
<img src="img/nim.svg" alt="three piles of 3, 4 and 5 stones, laid out in the columns four, two and one; the two stones in the column two are orange, and all the others are in pairs"/>
<p>Now everything is in pairs, and it is my turn. Whatever I do, I have to break up a pair. And then you make everything even again.</p>

<h3 id="why-it-works">Why Can You Always Do That?</h3>
<p>There are two things to see:</p>
<ul>
<li><b>If everything is even, every move spoils it.</b> A move changes only one pile. So in some column something comes in or goes, and there it isn't even any more.</li>
<li><b>If something is odd, you can always make it even.</b> Take the largest thing that is odd. Some pile has it. Take it away from that pile, and then put back smaller things until the rest is right. The four is more than the two and the one together, so there is always enough.</li>
</ul>
<p>An empty table is even. So whoever always leaves everything even takes the last stone in the end.</p>
<p>How often have you lost before you begin? Take three piles with one to nine stones each. That gives 729 beginnings, and with only 48 of them everything is even. So say politely that you would like to begin.</p>

<h3 id="grundy-values">You May Only Take 1, 3 or 4</h3>
<p>Now change the rule. You still take from one pile, but only one stone, or three, or four. Then a pile of seven isn't worth a seven any more. What is it worth?</p>
<p>Ask where you can get to. The value of a pile is <b>the smallest number you can't get to</b>. Begin with no stone at all, that is worth 0, and go on from there:</p>
<table class="steps">
<thead><tr><th>stones</th><th>you can leave</th><th>they are worth</th><th>so it is worth</th></tr></thead>
<tbody>
<tr><td>1</td><td>0</td><td>0</td><td>1</td></tr>
<tr><td>2</td><td>1</td><td>1</td><td>0</td></tr>
<tr><td>3</td><td>2, 0</td><td>0, 0</td><td>1</td></tr>
<tr><td>4</td><td>3, 1, 0</td><td>1, 1, 0</td><td>2</td></tr>
<tr><td>5</td><td>4, 2, 1</td><td>2, 0, 1</td><td class="result">3</td></tr>
<tr><td>6</td><td>5, 3, 2</td><td>3, 1, 0</td><td>2</td></tr>
<tr><td>7</td><td>6, 4, 3</td><td>2, 2, 1</td><td>0</td></tr>
</tbody>
</table>
<p>Then it starts again from the beginning, every seven stones. A pile worth 0 is bad for the one whose turn it is.</p>
<p>And why the smallest number that is missing? Because then a pile worth 3 is like a pile of three stones. You can make a 2, a 1 or a 0 of it, just as there. So the old trick works with the values:</p>
<p>There are piles of 4, 5 and 7. They are worth 2, 3 and 0. The twos are a pair, but there is a one too many. So make a 2 out of the 3. Take one stone from the pile of five, and you have won.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what kind of game it is:</p>
<ul>
<li><b>Several games at once, and each turn you move in one of them.</b> Then take this. You only need the value of each one.</li>
<li><b>A single game, and you can write down all positions.</b> Then <a href="../retrograde-analysis/index.html">work backwards from the end</a>. That also works if there is a draw.</li>
<li><b>Each player has their own pieces, as in chess.</b> Then this doesn't work.</li>
<li><b>Luck or hidden cards.</b> Then it doesn't work either.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Who takes the last one, does he win or lose?</b> If he loses, play in the same way at first. Only when your move would leave nothing but single stones, leave an odd number of them.</p>
<p><b>Don't add up the values.</b> Two piles worth 3 aren't worth 6 but 0, for they are a pair. Take each apart into four, two and one, and keep what is odd.</p>
<p><b>A move that makes two piles of one.</b> Then the value of that move is what is left over when you put the two together.</p>
<p><b>It doesn't have to repeat.</b> With a fixed set of moves it does in the end, but sometimes only after a long while.</p>
<p>The game is called Nim, and Charles Bouton solved it in 1901. Roland Sprague and Patrick Grundy found in 1935 and 1939 that all games of this kind are really Nim. Putting together what is odd is what computers call XOR.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>left_over(piles) {        # what is odd, as one number
  return piles[1] xor piles[2] xor ... xor piles[n]
}

your_move(piles) {
  x <- left_over(piles)
  if x = 0: you lose against a good player
  for each pile {
    rest <- pile xor x
    if rest &lt; pile: leave rest stones there and stop
  }
}

value(position) {                 # for any other rule
  reached <- value(q) for each q you can get to
  return the smallest number not in reached
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Play against the computer. Click on a stone, and you take it and all to the right of it. On the right you see how the piles are made up. If you make everything even each time, you win. Make one mistake, and it is over. Below you can try other rules, and see what a pile is worth.</p>
'''
demo_js = ESC + r'''

let sgHeaps = [3, 4, 5], sgOver = false;
function sgDraw(msg) {
    const n = sgHeaps.length, W = 480, x = nimSum(sgHeaps), bits = Math.max(3, Math.max(...sgHeaps, 1).toString(2).length);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (n * 34 + 78) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the piles; click a stone to take it and those to its right">';
    for (let i = 0; i < bits; i++) svg += '<text x="' + (300 + i * 36) + '" y="16" text-anchor="middle" font-size="13" fill="gray">' + 2 ** (bits - 1 - i) + '</text>';
    sgHeaps.forEach((h, k) => {
        const y = 40 + k * 34;
        for (let j = 0; j < h; j++) svg += '<circle data-h="' + k + '" data-j="' + j + '" cx="' + (30 + j * 21) + '" cy="' + y + '" r="8" fill="#999999" stroke="black" style="cursor: pointer;"/>';
        svg += '<text x="' + 270 + '" y="' + (y + 5) + '" text-anchor="end" font-size="15">' + h + '</text>';
        h.toString(2).padStart(bits, '0').split('').forEach((b, i) => svg += '<text x="' + (300 + i * 36) + '" y="' + (y + 5) + '" text-anchor="middle" font-size="15">' + (b === '1' ? 2 ** (bits - 1 - i) : '·') + '</text>');
    });
    const yx = 40 + n * 34;
    svg += '<line x1="283" y1="' + (yx - 14) + '" x2="' + (300 + bits * 36 - 18) + '" y2="' + (yx - 14) + '" stroke="#999999"/><text x="270" y="' + (yx + 5) + '" text-anchor="end" font-size="13" fill="gray">how many</text>';
    x.toString(2).padStart(bits, '0').split('').forEach((b, i) => svg += '<text x="' + (300 + i * 36) + '" y="' + (yx + 5) + '" text-anchor="middle" font-size="13" fill="' + (b === '1' ? 'darkorange' : 'gray') + '">' + (b === '1' ? 'odd' : 'even') + '</text>');
    document.getElementById('sgfig').innerHTML = svg + '</svg>';
    document.getElementById('sgnote').textContent = msg + (sgOver ? '' : x ? ' Something is odd, so you can win.' : ' Everything is even. If the computer makes no mistake, you lose.');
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
    if (sgHeaps.every(h => !h)) { sgOver = true; sgDraw('You took ' + took + ' from pile ' + (k + 1) + ', and that was the last stone. You have won!'); return; }
    let mv = nimMove(sgHeaps), how = 'makes everything even: it takes ';
    if (!mv) { const i = sgHeaps.findIndex(h => h > 0); mv = [i, sgHeaps[i] - 1]; how = 'can’t make anything even and hopes that you slip: it takes '; }
    const ct = sgHeaps[mv[0]] - mv[1]; sgHeaps[mv[0]] = mv[1];
    if (sgHeaps.every(h => !h)) { sgOver = true; sgDraw('You took ' + took + ' from pile ' + (k + 1) + '. The computer takes the last stone and has won.'); return; }
    sgDraw('You took ' + took + ' from pile ' + (k + 1) + '. The computer ' + how + ct + ' from pile ' + (mv[0] + 1) + '. Your move.');
}
function sgTable() {
    const out = document.getElementById('sgtab');
    const S = document.getElementById('sgs').value.split(/[\s,]+/).filter(Boolean).map(Number);
    if (!S.length || S.some(s => !Number.isInteger(s) || s < 1 || s > 50)) { out.innerHTML = '<p>Type in how many stones you may take, from 1 to 50.</p>'; return; }
    const g = subtractionGrundy(S, 60);
    let period = 0;
    for (let p = 1; p <= 30 && !period; p++) if (g.slice(20).every((v, i) => v === g[20 + i - p])) period = p;
    out.innerHTML = '<p class="sgrow">' + g.map((v, n) => '<span title="' + n + ' stones"' + (v ? '' : ' style="color: darkorange;"') + '>' + v + '</span>').join(' ') + '</p><p>That is what a pile of 0, 1, 2 and so on up to 60 stones is worth. With one that is worth 0 (orange) you lose if it is your turn.' + (period ? ' From 20 stones on it repeats every ' + (period === 1 ? 'stone' : period + ' stones') + '.' : '') + '</p>';
}
function sgInit() { document.getElementById('sgfig').addEventListener('click', sgClick); sgDraw('Your move.'); sgTable(); }
'''
demo_html = r'''
<style>.sgrow { font-family: var(--mono, monospace); font-size: 0.75em; overflow-wrap: anywhere; }</style>
<div id="demo">
  <button onClick="sgNew()">Other piles</button>
  <div id="sgfig"></div>
  <p id="sgnote"></p>
  <p><label>you may take <input id="sgs" value="1, 3, 4" size="12" onchange="sgTable()" /></label> <button onClick="sgTable()">What is a pile worth?</button></p>
  <div id="sgtab"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.2307/1967631">Nim, a Game with a Complete Mathematical Theory</a> - Bouton (1901).</li>',
 '<li>Winning Ways for Your Mathematical Plays - Berlekamp, Conway and Guy (1982), the classic on combinatorial games.</li>',
]
page('sprague-grundy/index.html', 'Nim and the Sprague-Grundy Theorem', body, 'cores/sprague-grundy.js', demo_js, demo_html, 'sgInit();', further)
