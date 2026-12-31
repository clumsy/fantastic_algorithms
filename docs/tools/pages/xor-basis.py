import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In an old house somebody has made a mess of the wiring. Each switch works on several lamps at once. If you press it, the lamps that were on go off, and those that were off go on.</p>
<p>Can you get all lamps to burn? Can you get only the one in the kitchen? With thirty switches there are a thousand million ways to press them, too many to try.</p>
<p>But most of the switches bring nothing new. What one of them does, you can do with two others. Throw those away, keep a handful, and every such question takes a few steps.</p>
<p>The same thing hides in error-correcting codes, in games, and in many tasks where numbers are combined bit by bit.</p>
<p>I like it because you sort out what is useless and don't lose a single possibility.</p>

<h3 id="the-basis">Four Switches</h3>
<p>There are four lamps, $A$, $B$, $C$ and $D$, and four switches. Each switch works on two lamps:</p>
<img src="img/switches.svg" alt="four switches above and four lamps below; switch 1 is wired to B and D, switch 2 to A and D, switch 3 in red to A and B, switch 4 to B and C"/>
<p>Pressing twice changes nothing, and the order doesn't matter either. So each switch is pressed or not, and that makes $16$ ways. Do they give $16$ different patterns?</p>
<p>Go through the switches one by one. For each lamp keep at most one combination that <em>begins</em> with it. If there is one already, combine the new switch with it. What both have goes out, and what only one has stays:</p>
<table class="steps words">
<thead><tr><th>switch</th><th>works on</th><th>combine with</th><th>what remains</th></tr></thead>
<tbody>
<tr><td>1</td><td>B D</td><td></td><td class="result">B D, keep it for B</td></tr>
<tr><td>2</td><td>A D</td><td></td><td class="result">A D, keep it for A</td></tr>
<tr><td>3</td><td>A B</td><td>A D, then B D</td><td>nothing</td></tr>
<tr><td>4</td><td>B C</td><td>B D</td><td class="result">C D, keep it for C</td></tr>
</tbody>
</table>
<p>Look at switch 3. Together with $A\,D$ the $A$ goes out and $B\,D$ is left. Together with $B\,D$ nothing is left at all. So switch 3 does the same as 1 and 2 together, and you can do without it.</p>
<p>Three combinations are kept. Each can be used or not, so there are $2 \cdot 2 \cdot 2 = 8$ patterns, and not $16$.</p>

<h3 id="queries">Can It Be Done?</h3>
<p>You want all four lamps on. Look at the first one, $A$. Only the combination for $A$ can switch it on without spoiling it later, so take it:</p>
<table class="steps words">
<thead><tr><th>still to do</th><th>take</th><th>then left</th></tr></thead>
<tbody>
<tr><td>A B C D</td><td>A D</td><td>B C</td></tr>
<tr><td>B C</td><td>B D</td><td>C D</td></tr>
<tr><td>C D</td><td>C D</td><td class="result">nothing</td></tr>
</tbody>
</table>
<p>Nothing is left to do, so it works. If you follow it back, you only have to press switches 2 and 4.</p>
<p>And lamp $A$ alone? Take $A\,D$, and $D$ is left. But no combination begins with $D$. So it can't be done, whatever you press. You could have guessed it. Each switch changes two lamps, so the number of burning lamps is always even.</p>

<h3 id="the-same-with-numbers">The Same with Numbers</h3>
<p>Give the lamps the values $8$, $4$, $2$ and $1$. Then the four switches are the numbers $5$, $9$, $12$ and $6$. Combining is what programmers call XOR, and a computer does it in a single step.</p>
<p>Now you can ask for the <em>largest</em> number you can make from some of them. Begin at the top. Take $9$, because it switches on the $8$. With $5$ it gets $12$, and that is more. With $3$ it gets $15$, more again. <b>You never regret it</b>, because a higher lamp is worth more than all lower ones together.</p>

<h3 id="lights-out">Lights Out</h3>
<p>There is a game with $25$ lamps in a square. If you press one, it changes, and so do its neighbours above, below, left and right. Can you get all of them dark?</p>
<p>That is the old house again, with $25$ switches. If you sort them out, $23$ are kept and two are useless. So only one in four boards can be solved. If yours is one of them, there are four ways to do it.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Look at what happens when you combine:</p>
<ul>
<li><b>Bits that cancel.</b> Take this. It needs a handful of numbers, however long the list is.</li>
<li><b>Ordinary numbers with ordinary sums.</b> The idea is the same, and it is called <a href="../gauss-jordan/index.html">elimination</a>.</li>
<li><b>Exactly two of the numbers, not any number of them.</b> That is a different question. Sort the numbers by their bits in a tree and look for the best partner.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Is "nothing" allowed?</b> Pressing no switch at all is one of the $8$ patterns. If you have to press at least one, it only counts when a switch was useless. Here it does, with 1, 2 and 3.</p>
<p><b>Remember where it came from.</b> What you keep is often a mixture. If you want to know which switches to press, write down for each combination which ones are in it.</p>
<p><b>You can't take one out again.</b> Putting in is easy. If switches also disappear, you have to build it anew, or look at the times cleverly and work through <a href="../offline-dynamic-connectivity/index.html">all changes at once</a>.</p>
<p>In books the kept combinations are a basis, and their number is the rank. It is linear algebra with only two numbers, $0$ and $1$, where $1 + 1 = 0$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>insert(x) {              # keep[i] begins with lamp i
  for each lamp i, from the first to the last:
    if x has lamp i {
      if keep[i] is empty { keep[i] <- x; return }
      x <- x xor keep[i]
    }
  # nothing left: x was useless
}

possible(goal) {
  for each lamp i, from the first to the last:
    if goal has lamp i {
      if keep[i] is empty: return no
      goal <- goal xor keep[i]
    }
  return yes
}

largest() {
  x <- 0
  for each lamp i, from the first to the last:
    x <- max(x, x xor keep[i])
  return x
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the game with $25$ lamps. Click on them until you have a board you like, and let the page solve it. The ones to press get a thick border. Three of four boards can't be solved, so try a few. Below you can put in your own numbers.</p>
'''
demo_js = ESC + r'''

let loOn = 0, loSol = null;
function loDraw() {
    let svg = '<svg viewBox="0 0 230 230" width="230" height="230" xmlns="http://www.w3.org/2000/svg">';
    for (let i = 0; i < 25; i++) {
        const r = Math.floor(i / 5), c = i % 5, on = loOn >> i & 1, press = loSol && (loSol.x >> i & 1);
        svg += '<rect x="' + (5 + c * 44) + '" y="' + (5 + r * 44) + '" width="40" height="40" rx="5" fill="' + (on ? 'gold' : '#eeeeee') + '" stroke="' + (press ? 'red' : '#999999') + '" stroke-width="' + (press ? 4 : 1) + '" data-i="' + i + '" style="cursor: pointer"/>';
    }
    document.getElementById('lofig').innerHTML = svg + '</svg>';
    document.getElementById('lofig').querySelectorAll('rect').forEach(el => el.onclick = () => { loOn ^= 1 << Number(el.getAttribute('data-i')); loSol = null; loDraw(); });
    document.getElementById('loout').textContent = loSol === null ? 'Lights on: ' + [...Array(25).keys()].filter(i => loOn >> i & 1).length + '.' : loSol ? 'Press the ' + [...Array(25).keys()].filter(i => loSol.x >> i & 1).length + ' lamps with the thick border, in any order.' : 'This board never gets dark, whatever you press.';
}
function loSolve() { loSol = lightsOut(5, loOn) || false; loDraw(); }
function loRandom() { loOn = Math.floor(Math.random() * (1 << 25)); loSol = null; loDraw(); }
function xbRun() {
    const xs = document.getElementById('xbin').value.split(/[\s,]+/).filter(Boolean).map(Number).filter(v => Number.isInteger(v) && v >= 0 && v < 2 ** 30);
    const B = new XorBasis(30); xs.forEach(x => B.insert(x));
    const basis = B.b.filter(Boolean).reverse();
    document.getElementById('xbout').textContent = 'Of ' + xs.length + (xs.length === 1 ? ' number ' : ' numbers ') + B.rank + (B.rank === 1 ? ' is kept' : ' are kept') + (basis.length ? ' (' + basis.join(', ') + ')' : '') + '. They make ' + B.count() + (B.count() === 1 ? ' result' : ' different results') + ', and the largest is ' + B.maxXor() + '.';
}
'''
demo_html = r'''
<div id="demo">
  <p><button onClick="loSolve()">Solve</button> <button onClick="loRandom()">Another board</button> <button onClick="loOn = 0; loSol = null; loDraw()">All dark</button></p>
  <div id="lofig"></div>
  <p id="loout"></p>
  <p><input id="xbin" type="text" size="30" value="5 9 12 6" oninput="xbRun()"/></p>
  <p id="xbout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1080/0025570X.1998.11996658">Turning Lights Out with Linear Algebra</a> - Anderson and Feil (1998), Mathematics Magazine.</li>',
 '<li><a rel="external" href="https://github.com/kth-competitive-programming/kactl/blob/main/content/numerical/SolveLinearBinary.h">SolveLinearBinary.h</a> - KACTL, linear systems over GF(2) with bitsets.</li>',
]
page('xor-basis/index.html', 'XOR Basis: Gaussian Elimination over GF(2)', body, 'cores/xor-basis.js', demo_js, demo_html, 'loRandom(); xbRun();', further)
