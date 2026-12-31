import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Eight people sit at a round table. All of them shake hands at the same time, in pairs, and no arms may cross. In how many ways can they do it? In $14$.</p>
<p>In how many ways can you nest four pairs of brackets? Also $14$. In how many ways can you cut a hexagon into triangles? $14$ again. That can't be chance. These must be the same question in different clothes.</p>
<p>They are, and there are more than $200$ of them. The answers are $1, 2, 5, 14, 42, 132, 429$ and so on. They are called Catalan numbers, after Eugène Catalan. A mathematician in Mongolia, Minggatu, had found them a hundred years before him.</p>
<p>I like it because a trick with a mirror turns a hard question into a subtraction.</p>

<h3 id="six-people">Six People</h3>
<p>Begin with two people. There is one way. With four there are two, because one pair can't sit across the other. With six people there are five:</p>
<img src="img/hands.svg" alt="five round tables with six people each, and on each table three lines that join them in pairs without crossing"/>
<p><b>How do you find them without forgetting one?</b> Look at person $1$. She may shake hands with $2$, $4$ or $6$. She can't take $3$, because then $2$ sits alone on one side of her arm.</p>
<table class="steps">
<thead><tr><th>person 1 with</th><th>on one side</th><th>on the other</th><th>ways</th></tr></thead>
<tbody>
<tr><td>2</td><td>nobody</td><td>4 people, 2 ways</td><td>1 &middot; 2 = 2</td></tr>
<tr><td>4</td><td>2 people, 1 way</td><td>2 people, 1 way</td><td>1 &middot; 1 = 1</td></tr>
<tr><td>6</td><td>4 people, 2 ways</td><td>nobody</td><td>2 &middot; 1 = 2</td></tr>
<tr><td></td><td></td><td></td><td class="result">5</td></tr>
</tbody>
</table>
<p>Her arm cuts the table in two. Each part is a smaller table of the same kind, and you know those already.</p>
<p><b>For eight people do the same.</b> The numbers so far are $1, 1, 2, 5$. Pair them from both ends and add: $1 \cdot 5 + 1 \cdot 2 + 2 \cdot 1 + 5 \cdot 1 = 14$. The next one is $1 \cdot 14 + 1 \cdot 5 + 2 \cdot 2 + 5 \cdot 1 + 14 \cdot 1 = 42$.</p>

<h3 id="one-object-three-ways">The Same Thing in Other Clothes</h3>
<p>Go round the table. When you meet a pair for the first time, write "(". When you meet it for the second time, write ")". So each way to shake hands gives you brackets that fit together, and you can go back from the brackets to the hands.</p>
<img src="img/three.svg" alt="the brackets (()())() shown as eight people at a round table with four arms that don't cross, as a tree with four nodes, and as a hexagon cut into four triangles"/>
<p><b>Trees.</b> The first bracket has a partner. What is between them goes to the left, and what comes after goes to the right. Do the same with each part, and you get a tree.</p>
<p><b>Polygons.</b> Take the triangle on one fixed side. What is left over on its two sides are smaller polygons.</p>
<p><b>Everything here splits in the same way</b>, into two smaller things of the same kind. That is why the numbers must be the same. If you meet a new question that splits like this, you know the answer already.</p>

<h3 id="the-reflection">The Mirror</h3>
<p>There is a shorter way than adding up all the numbers before. Take three pairs of brackets. Read "(" as a step up and ")" as a step down. You start at $0$ and end at $0$, and you must never go below.</p>
<p><b>First forget the rule.</b> Three steps up and three down can be ordered in $20$ ways. How many of them break the rule?</p>
<img src="img/mirror.svg" alt="the walk ())(() goes below zero after three steps; from there on it is reflected, and the reflected walk ends at minus two"/>
<p>Take one that does. Look at the moment when it first comes to $-1$. From there on, turn every step round, as in a mirror. The walk now ends at $-2$, so it has two steps up and four down.</p>
<p><b>This works in both directions.</b> Every walk to $-2$ must come past $-1$. So you can turn it back, and you get exactly one bad walk. There are $15$ ways to order two steps up and four down. So $15$ walks are bad, and $20 - 15 = 5$ are good.</p>
<p>For four pairs it is $70 - 56 = 14$. With a little algebra this becomes
$$C_n = \binom{2n}{n} - \binom{2n}{n+1} = \frac{1}{n+1} \binom{2n}{n}.$$
Here $\binom{2n}{n}$ is the number of ways to choose $n$ things from $2n$.</p>

<h3 id="computing">How Fast They Grow</h3>
<p>Each number is nearly four times the one before. For $10$ pairs there are $16{,}796$ ways, and for $20$ pairs more than six billion.</p>
<p><b>That is worth knowing before you write a program.</b> A search tree for ten keys can have $16{,}796$ shapes. You can try all of them and take the best. For twenty keys you can't, and you need something like <a href="../optimal-bst/index.html">Optimal Binary Search Trees</a>.</p>
<p><b>To compute the next one</b>, multiply by $2(2k + 1)$ and divide by $k + 2$. From $C_3 = 5$ you get $5 \cdot 14 / 5 = 14$. It always comes out even.</p>
<p><b>Do you need a random one?</b> For tests you may want a random tree, and all shapes should be equally likely. Shuffle $n + 1$ steps up and $n$ steps down and put them in a circle. There is exactly one place to start from which you never come back to $0$. Start there, drop the first step, and you have your brackets.</p>
<p><b>Do you need number $1{,}000$ of the list?</b> You can build it directly. For each place, count how many begin with "(", and skip them if your number is larger. This is the same idea as in <a href="../permutation-rank/index.html">Ranking Permutations</a>.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>catalan(n) {
  c <- 1
  for k in 0..n-1:
    c <- c * 2 * (2 * k + 1) / (k + 2)
  return c
}

number(n, r) {              # brackets number r
  w <- ""
  while w is shorter than 2 * n {
    k <- how many go on with "(" here
    if r &lt; k: w <- w + "("
    else {
      r <- r - k
      w <- w + ")"
    }
  }
  return w
}

random_brackets(n) {
  s <- n + 1 ups and n downs, shuffled
  start just after the last lowest point
  go round once, and drop the first up
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose how many pairs you want, and which number in the list. You see the brackets as a walk that never goes below zero, as a tree, and as a polygon cut into triangles. With "random" all of them are equally likely.</p>
'''
demo_js = ESC + r'''

let caN = 5, caW = '';
function caShow(w) {
    caW = w; const n = w.length / 2, t = dyckToTree(w), diag = treeToTriangulation(t), out = document.getElementById('caout');
    const U = Math.min(24, 420 / Math.max(1, 2 * n)), H = Math.max(...[...w].reduce((a, c) => (a.push(a[a.length - 1] + (c === '(' ? 1 : -1)), a), [0])) * U + 20;
    let h = 0, pts = '10,' + (H - 10); [...w].forEach((c, i) => { h += c === '(' ? 1 : -1; pts += ' ' + (10 + (i + 1) * U) + ',' + (H - 10 - h * U); });
    let svg = '<svg viewBox="0 0 ' + (20 + 2 * n * U) + ' ' + H + '" width="' + Math.min(90, 20 + 8 * n) + '%" xmlns="http://www.w3.org/2000/svg"><line x1="10" y1="' + (H - 10) + '" x2="' + (10 + 2 * n * U) + '" y2="' + (H - 10) + '" stroke="gray"/><polyline points="' + pts + '" fill="none" stroke="red" stroke-width="2"/></svg>';
    // tree, laid out by in-order position
    const pos = []; let k = 0; const place = (t, d) => { if (!t) return null; const l = place(t[0], d + 1), me = { x: k++, d }; pos.push(me); const r = place(t[1], d + 1); me.l = l; me.r = r; return me; };
    const root = place(t, 0), depth = Math.max(0, ...pos.map(p => p.d)), TW = Math.max(60, Math.min(400, 40 * n)), TX = p => 15 + (n > 1 ? p.x / (n - 1) : 0.5) * (TW - 30), TY = p => 15 + p.d * 40;
    let tree = '<svg viewBox="0 0 ' + TW + ' ' + (30 + depth * 40) + '" width="' + Math.round(TW / 8) + '%" xmlns="http://www.w3.org/2000/svg">';
    pos.forEach(p => [p.l, p.r].forEach(c => { if (c) tree += '<line x1="' + TX(p) + '" y1="' + TY(p) + '" x2="' + TX(c) + '" y2="' + TY(c) + '" stroke="gray"/>'; }));
    pos.forEach(p => tree += '<circle cx="' + TX(p) + '" cy="' + TY(p) + '" r="6" fill="white" stroke="black"/>');
    tree += '</svg>';
    // triangulation of the (n + 2)-gon
    const m = n + 2, R = 100, cx = 120, cy = 115, V = Array.from({ length: m }, (_, i) => [cx + R * Math.cos(Math.PI / 2 + 2 * Math.PI * (i + 0.5) / m), cy + R * Math.sin(Math.PI / 2 + 2 * Math.PI * (i + 0.5) / m)]);
    let poly = '<svg viewBox="0 0 240 230" width="35%" xmlns="http://www.w3.org/2000/svg"><polygon points="' + V.map(p => p.join(',')).join(' ') + '" fill="none" stroke="currentColor"/>';
    diag.forEach(([a, b]) => poly += '<line x1="' + V[a][0] + '" y1="' + V[a][1] + '" x2="' + V[b][0] + '" y2="' + V[b][1] + '" stroke="red" stroke-width="1.5"/>');
    poly += '</svg>';
    out.innerHTML = '<p><code>' + escapeHtml(w || '(empty)') + '</code>, rank ' + dyckRank(w).toLocaleString('en-US') + ' of C<sub>' + n + '</sub> = ' + catalan(n).toLocaleString('en-US') + '.</p>' + svg + '<div>' + tree + poly + '</div>';
}
function caN_() { const n = Math.floor(Number(document.getElementById('can').value)); return n >= 0 && n <= 200 ? n : null; }
function caRank() {
    const n = caN_(), out = document.getElementById('caout'); if (n === null) { out.textContent = 'n from 0 to 200.'; return; }
    let r; try { r = BigInt(document.getElementById('carank').value.trim() || '0'); } catch (e2) { out.textContent = 'The number must be a whole number.'; return; }
    const c = catalan(n); if (r < 0n || r >= c) { out.textContent = 'For ' + n + ' pairs the numbers go from 0 to ' + (c - 1n).toLocaleString('en-US') + '.'; return; }
    caShow(dyckUnrank(n, r));
}
function caRandom() { const n = caN_(); if (n === null) { document.getElementById('caout').textContent = 'n from 0 to 200.'; return; } caShow(randomDyck(n)); document.getElementById('carank').value = dyckRank(caW).toString(); }
function caNext(d) { const n = caN_(); if (n === null || !caW || caW.length !== 2 * n) return; const c = catalan(n); let r = (dyckRank(caW) + BigInt(d) + c) % c; document.getElementById('carank').value = r.toString(); caShow(dyckUnrank(n, r)); }
'''
demo_html = r'''
<div id="demo">
  pairs <input id="can" value="4" size="4"/> number <input id="carank" value="6" size="22"/>
  <button onClick="caRank()">Show</button>
  <button onClick="caNext(-1)">&larr;</button>
  <button onClick="caNext(1)">&rarr;</button>
  <button onClick="caRandom()">Random</button>
  <div id="caout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1017/CBO9781139871495">Catalan Numbers</a> - Stanley (2015), Cambridge University Press, 214 families and the maps between them.</li>',
 '<li><a rel="external" href="https://doi.org/10.1215/S0012-7094-47-01423-3">A Problem of Arrangements</a> - Dvoretzky and Motzkin (1947), the cycle lemma.</li>',
]
page('catalan-numbers/index.html', 'Catalan Numbers', body, 'cores/catalan-numbers.js', demo_js, demo_html, 'caRank();', further)
