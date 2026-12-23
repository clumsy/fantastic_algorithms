import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>How many different necklaces can you make from four beads, each black or
white? There are $16$ ways to colour the beads, but many of them are the
same necklace, turned a little. Sort them by hand, and six are left.
Burnside's lemma gets the six without sorting anything.</p>
<p>Burnside's lemma and Pólya's enumeration theorem count objects up to
symmetry: necklaces that are the same
when rotated, bracelets that may also be turned over, cubes painted in
$k$ colours, chemical isomers, graphs up to relabelling. Counting
colourings is easy, $k^n$ for $n$ positions; counting the
<em>different-looking</em> ones by listing them and removing duplicates
takes time proportional to $k^n$. Burnside's lemma gets the answer from
the symmetries alone, which are usually few: $24$ rotations of a cube,
$2n$ symmetries of a bracelet. Chemists count isomers this way, which is
what Pólya developed his theory for in 1937, and it is a standard tool
in combinatorics and in contest problems. The lemma is older than its
name: Cauchy and Frobenius knew it, and Burnside's 1897 book made it
popular. I like it because it counts orbits without ever finding one.</p>

<h3 id="averaging-fixed-points">Averaging Fixed Points</h3>
<p>Why should an average give a count? Look at the four turns of the
four-bead necklace, and at how often each necklace survives one of them
unchanged. A necklace that looks different in all four positions is listed
four times among the $16$ and survives only the turn by $0$:
$4 \cdot 1 = 4$. The all-white one is listed once and survives every turn:
$1 \cdot 4 = 4$. The one with alternating colours is listed twice and
survives two turns: $2 \cdot 2 = 4$. Every necklace adds $4$ to the total,
so dividing by $4$ counts the necklaces.</p>
<p>Let a group $G$ of symmetries act on a set $X$ of colourings; the
<em>orbit</em> of a colouring is everything it can be turned into, and
we want the number of orbits. Burnside's lemma:
$$|X / G| = \frac{1}{|G|} \sum_{g \in G} |\text{Fix}(g)|,$$
the average number of colourings a symmetry leaves unchanged. The proof
counts pairs $(g, x)$ with $g x = x$ in two ways. By $g$, that is the sum
above. By $x$, each $x$ is fixed by its stabiliser, and the
orbit-stabiliser theorem says the stabiliser has $|G| / |\text{orbit}(x)|$
elements, so each orbit contributes exactly $|G|$ pairs in total.</p>
<p>The fixed colourings of a symmetry are easy to count. A symmetry is a
permutation of the positions, and it fixes a colouring exactly when every
cycle of the permutation is one colour. With $c(g)$ cycles that gives
$k^{c(g)}$ colourings, and the count is
$\frac{1}{|G|} \sum_g k^{c(g)}$. For a necklace of $4$ beads in $2$
colours, the rotations by $0, 1, 2, 3$ steps have $4, 1, 2, 1$ cycles and
fix $16, 2, 4, 2$ colourings: $(16 + 2 + 4 + 2) / 4 = 6$.</p>
<img src="img/necklaces.svg" alt="the 16 black-and-white colourings of a four-bead necklace grouped into 6 classes of rotations, and a table: rotations by 0, 1, 2 and 3 steps fix 16, 2, 4 and 2 colourings, which average to 6" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="necklaces-and-cubes">Necklaces, Bracelets and Cubes</h3>
<p>Rotating a necklace of $n$ beads by $r$ steps splits it into
$\gcd(n, r)$ cycles, so in the count $\frac{1}{|G|} \sum_g k^{c(g)}$ above the rotation by $r$ contributes
$k^{\gcd(n, r)}$. Group the rotations by that gcd: $\gcd(n, r) = n/d$ exactly when $r = (n/d)\, j$ with
$\gcd(j, d) = 1$, and there are $\varphi(d)$ such $j$ below $d$. So the sum over $r$ becomes a sum over the
divisors $d$, and the count is $\frac{1}{n} \sum_{d \mid n} \varphi(d)\, k^{n/d}$.
For a prime $n = p$ every rotation but the identity has one cycle, so the count
is $(k^p - k)/p + k$; that it is a whole number is Fermat's little theorem, in <a href="../fermat-euler/index.html#alternative-intuition">Fermat's Little Theorem and Euler's Theorem</a>.
Bracelets add the $n$ reflections. The $24$ rotations of a cube permute
its $6$ faces with $6, 3, 4, 3, 2$ cycles in five kinds, and with $3$
colours the count is $57$. The tests check all of these against
brute-force orbit counting.</p>
<p>Pólya's refinement counts by how many positions get each colour.
Replace $k^{c(g)}$ by $\prod_{\text{cycles}} (x_1^{\ell} + x_2^{\ell} + \dots)$
over the cycle lengths $\ell$, the <em>cycle index</em>; the coefficient
of $x_1^{a} x_2^{b} \cdots$ after averaging is the number of patterns with
$a$ positions of the first colour, $b$ of the second, and so on. For
$8$-bead necklaces with $m$ black beads the counts are
$1, 1, 4, 7, 10, 7, 4, 1, 1$ for $m = 0, \dots, 8$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>burnside(G, k) {               # G: the symmetries, as permutations of the positions
  total <- 0
  for g in G: total <- total + k ^ (number of cycles of g)
  return total / |G|
}

polya_two_colours(G) {          # counts by number of black positions
  for g in G: add the polynomial  product over cycles of length l of (1 + x^l)
  return the sum of those polynomials divided by |G|
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose an object and a number of colours. The demo lists the
symmetries by cycle type with the colourings each fixes, the average,
and for two colours Pólya's counts by number of black positions. For
small cases it also lists one colouring of every class.</p>
'''
demo_js = ESC + r'''

function buGroup() {
    const kind = document.getElementById('buk').value, n = +document.getElementById('bun').value;
    if (kind === 'cube') return { G: cubeFaces(), name: 'faces of a cube', n: 6 };
    return kind === 'necklace' ? { G: rotations(n), name: n + '-bead necklace (rotations)', n } : { G: dihedral(n), name: n + '-bead bracelet (rotations and flips)', n };
}
function buRun() {
    const { G, name, n } = buGroup(), k = +document.getElementById('buc').value, K = BigInt(k);
    document.getElementById('bun').disabled = document.getElementById('buk').value === 'cube';
    const types = new Map();
    G.forEach(g => { const c = cycles(g).sort((a, b) => b - a).join(' + '); types.set(c, (types.get(c) || 0) + 1); });
    let rows = '<table class="butab"><tr><th>symmetries</th><th>cycle lengths</th><th>each fixes</th></tr>';
    [...types].sort((a, b) => a[0].split('+').length - b[0].split('+').length).forEach(([c, m]) => rows += '<tr><td>' + m + '</td><td>' + c + '</td><td>' + k + '<sup>' + c.split('+').length + '</sup> = ' + K ** BigInt(c.split('+').length) + '</td></tr>');
    let html = rows + '</table><p>' + name + ', ' + k + ' colours: ' + G.length + ' symmetries, ' + K ** BigInt(n) + ' colourings in all, <b>' + burnside(G, k) + '</b> up to symmetry.</p>';
    if (k === 2) html += '<p>by number of black positions (Pólya): ' + polyaTwoColours(G).map((c, m) => m + ': ' + c).join(', ') + '</p>';
    if (k ** n <= 4096) {                         // one colouring of every class, for small cases
        const seen = new Set(), reps = [];
        for (let x = 0; x < k ** n; x++) {
            const col = []; for (let i = 0, y = x; i < n; i++, y = Math.floor(y / k)) col.push(y % k);
            if (seen.has(col.join())) continue;
            reps.push(col);
            for (const g of G) { const img = new Array(n); col.forEach((c, i) => img[g[i]] = c); seen.add(img.join()); }
        }
        const COLS = ['white', 'black', '#d33', '#36c', '#2a9d3a', '#d07a00'];
        let svg = '<svg viewBox="0 0 480 ' + (Math.ceil(reps.length / 12) * 40 + 4) + '" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" aria-label="one colouring of every class">';
        reps.forEach((col, j) => {
            const cx = 20 + (j % 12) * 40, cy = 20 + Math.floor(j / 12) * 40, r = 12;
            if (document.getElementById('buk').value === 'cube') { const net = [[1, 0], [1, 2], [1, 1], [3, 1], [0, 1], [2, 1]]; col.forEach((c, i) => svg += '<rect x="' + (cx - 16 + net[i][0] * 8) + '" y="' + (cy - 12 + net[i][1] * 8) + '" width="8" height="8" fill="' + COLS[c] + '" stroke="black" stroke-width="0.6"/>'); }
            else { svg += '<circle cx="' + cx + '" cy="' + cy + '" r="' + r + '" fill="none" stroke="#999999"/>'; col.forEach((c, i) => { const a = Math.PI / 2 - 2 * Math.PI * i / n; svg += '<circle cx="' + (cx + r * Math.cos(a)).toFixed(1) + '" cy="' + (cy - r * Math.sin(a)).toFixed(1) + '" r="3.5" fill="' + COLS[c] + '" stroke="black" stroke-width="0.6"/>'; }); }
        });
        html += svg + '</svg>' + (document.getElementById('buk').value === 'cube' ? '<p class="bunote">each cube drawn unfolded: up above, down below, and left, front, right, back across the middle</p>' : '');
    }
    document.getElementById('buout').innerHTML = html;
}
'''
demo_html = r'''
<style>.butab { border-collapse: collapse; font-size: 0.8em; margin: 0.5em 0; } .butab td, .butab th { padding: 0.1em 0.7em; text-align: right; } .bunote { font-size: 0.8em; }</style>
<div id="demo">
  <label>object <select id="buk" onchange="buRun()"><option value="necklace" selected>necklace</option><option value="bracelet">bracelet</option><option value="cube">cube faces</option></select></label>
  <label>beads <select id="bun" onchange="buRun()"><option>4</option><option selected>6</option><option>8</option><option>12</option><option>30</option></select></label>
  <label>colours <select id="buc" onchange="buRun()"><option>2</option><option selected>3</option><option>4</option><option>10</option></select></label>
  <div id="buout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF02546665">Kombinatorische Anzahlbestimmungen für Gruppen, Graphen und chemische Verbindungen</a> - Pólya (1937).</li>',
 '<li>Theory of Groups of Finite Order - Burnside (1897), where the lemma became known.</li>',
]
page('burnside/index.html', 'Burnside\u2019s Lemma and Pólya Counting', body, 'cores/burnside.js', demo_js, demo_html, 'buRun();', further)
