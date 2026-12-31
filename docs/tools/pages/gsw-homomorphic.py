import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A jeweller doesn't trust her workers. So she locks the gold in a glass box with a pair of gloves built into it. They can bend the gold and polish it, but they can't take it out. When they have finished, she unlocks the box.</p>
<p>Can you do this with numbers? You give your numbers away, locked. Somebody calculates with them and never sees one. Only you can read the result.</p>
<p>A hospital could let a stranger look for patterns in its data, and the stranger would learn nothing about the patients. For thirty years nobody knew whether that is possible. In 2009 Craig Gentry showed that it is. In 2013 he found this simpler way together with Amit Sahai and Brent Waters.</p>
<p>I like it because the main idea fits into one sentence. A locked $1$ leaves the secret alone, and a locked $0$ wipes it out.</p>

<h3 id="a-secret-pair">A Secret Pair</h3>
<p>Your secret is a pair of numbers, here $(1, 3)$. All sums go round after ten, so you keep only the last digit. A locked bit is a small table of four numbers. To open it, multiply each row with the secret and add:</p>
<table class="steps">
<thead><tr><th>locked</th><th>first row</th><th>second row</th><th>gives</th></tr></thead>
<tbody>
<tr><td>4 9 / 7 2</td><td>4 &middot; 1 + 9 &middot; 3 = 31</td><td>7 &middot; 1 + 2 &middot; 3 = 13</td><td class="result">1, 3</td></tr>
<tr><td>1 3 / 4 2</td><td>1 &middot; 1 + 3 &middot; 3 = 10</td><td>4 &middot; 1 + 2 &middot; 3 = 10</td><td class="result">0, 0</td></tr>
</tbody>
</table>
<p>The first table gives the secret back unchanged. So it is a locked $1$. The second gives only zeros, so it is a locked $0$.</p>
<p>Many tables do the same. $8\ 1\ /\ 0\ 1$ is a locked $1$ too. So nobody can see from two tables whether the same bit is in them.</p>

<h3 id="multiplying">Calculating With Locked Bits</h3>
<p>Now multiply two tables, in the way that you multiply matrices. Take the locked $1$ and the locked $0$ from above:</p>
$$\begin{pmatrix} 4 & 9 \\ 7 & 2 \end{pmatrix} \begin{pmatrix} 1 & 3 \\ 4 & 2 \end{pmatrix} = \begin{pmatrix} 40 & 30 \\ 15 & 25 \end{pmatrix} \to \begin{pmatrix} 0 & 0 \\ 5 & 5 \end{pmatrix}$$
<p>Open it. $0 \cdot 1 + 0 \cdot 3 = 0$ and $5 \cdot 1 + 5 \cdot 3 = 20$, so you get zeros. It is a locked $0$, and $1 \cdot 0 = 0$. Nobody needed the secret for that.</p>
<p><b>Why does it work?</b> Two tables one after the other do the same as their product. If both leave the secret alone, it survives. If one of them wipes it out, it is gone. That is exactly "and".</p>
<p><b>With "and" and "not" you can build everything.</b> For "not" take the table that changes nothing and subtract yours from it. Out of these two you can build any program, just as every computer chip is built from such small steps.</p>

<h3 id="adding-mistakes">Now Make It Safe</h3>
<p>There is a problem. Everybody can find the pair from a few tables. A bit of school algebra is enough.</p>
<p>So make a small mistake in every number, on purpose. Then the table gives not exactly the secret but something close to it, and you round. How a few small mistakes stop everybody else is the story of <a href="../learning-with-errors/index.html">Learning with Errors</a>. The secret is also much longer than two numbers.</p>
<p><b>But now a new problem comes up.</b> When you multiply, the mistakes are multiplied too. With numbers up to a billion, a tiny mistake becomes huge in one step.</p>

<h3 id="ciphertexts-are-matrices">The Trick With Thirteen</h3>
<p>Say you have a number with a small mistake, and you need $13$ times that number. The mistake becomes $13$ times as large.</p>
<p>But suppose that you also have its double, its fourfold and its eightfold, each with a small mistake of its own. Then you only add. $13 = 8 + 4 + 1$. The mistake is now the sum of three small ones, and not $13$ times one.</p>
<p><b>So that is what the method does.</b> It locks each bit several times, once for every power of two. Before it multiplies, it writes one of the two tables in zeros and ones. Then no mistake is ever multiplied by more than $1$.</p>
<p>The tables get large, but the mistakes stay small.</p>

<h3 id="how-far-you-get">How Far You Get</h3>
<p>Small mistakes still add up. In the demo a fresh table has a mistake of about $170$, and at about $134$ million you can't read it any more. How many multiplications does that allow? It depends on the order:</p>
<table class="steps">
<thead><tr><th>multiplied</th><th>in pairs</th><th>one after another</th></tr></thead>
<tbody>
<tr><td>fresh</td><td>170</td><td>170</td></tr>
<tr><td>after 1 step</td><td>4,878</td><td></td></tr>
<tr><td>after 2 steps</td><td>914,731</td><td></td></tr>
<tr><td>after 3 steps</td><td class="result">143,660,338</td><td></td></tr>
<tr><td>after 6 steps</td><td></td><td>15,107</td></tr>
<tr><td>after 24 steps</td><td></td><td class="result">46,354</td></tr>
</tbody>
</table>
<img src="img/noise.svg" alt="the mistake on a scale where each step up is a factor of 100; multiplied in pairs it passes the red limit after three steps, multiplied one after another it stays far below after 24 steps"/>
<p><b>The two sides aren't equal.</b> The mistake of the left table is only added. The mistake of the right one is multiplied. So always put a fresh table on the right, and you can go on for a very long time.</p>
<p><b>And in the end you can clean up.</b> You lock your secret too and give it away. Then the stranger can carry out the opening itself inside the glass box. Out comes the same bit, still locked, with a small mistake again. This is called bootstrapping. After that there is no limit at all.</p>

<h3 id="what-to-watch-out-for">What It Costs</h3>
<p><b>Room.</b> In the demo one single bit becomes a table of $750 \times 25$ numbers, and that is only a toy. With safe settings it is several megabytes. Later methods put many bits into one table.</p>
<p><b>Time.</b> One step on a locked bit takes about ten milliseconds in good programs. An open bit takes less than a billionth of a second. So people use it for small and valuable questions, such as whether a name is on a list, or for small neural networks.</p>
<p><b>Nobody checks the work.</b> The stranger can't read your numbers, but he could calculate something else, and you would not notice. For that you need another method, such as <a href="../zero-knowledge/index.html">a proof without secrets</a>.</p>
<p><b>Don't write your own for real use.</b> There are libraries such as OpenFHE and TFHE. The demo here isn't safe.</p>
<p>In general the secret is a list $v$, and a locked bit $\mu$ is a table $C$ with $C v = \mu\, G v + e$. Here $e$ are the small mistakes, and $G$ holds the powers of two. To multiply, write $C_1$ in zeros and ones and multiply that by $C_2$. In books this is called fully homomorphic encryption.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>lock(bit):
  a random table that gives zeros with v,
  plus bit * G, plus small mistakes

open(C) {
  x <- the row for q/4 of C, times v
  return 1 if x is nearer to q/4 than to 0
}

both(C1, C2):    # "and"
  (C1 written in zeros and ones) * C2

not(C):          # "not"
  G - C

# a > b for the locked bits a1 a0 and b1 b0
larger:
  (a1 and not b1)
  or (a1 = b1 and a0 and not b0)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose two numbers. The page locks their bits, finds out on the locked bits which number is larger, and opens only the answer. The other two buttons multiply eight locked ones, once in pairs and once one after another. Watch how the mistakes grow.</p>
'''
demo_js = ESC + r'''

let gsP = null, gsK = null, gsR = null;
function gsInit() { gsP = gswParams(); gsR = seeded(Math.floor(Math.random() * 4294967296)); gsK = gswKeygen(gsP, gsR); }
const gsEnc = mu => gswEncrypt(gsP, gsK.A, mu, gsR), gsNeg = X => X.map(r => r.map(x => mod(-x, gsP.q))), gsPct = e => (100 * e / (gsP.q / 8)).toFixed(e < gsP.q / 800 ? 4 : 1) + '%';
function gsCompare() {
    if (!gsK) gsInit();
    const a = Number(document.getElementById('gsa').value), b = Number(document.getElementById('gsb').value), t0 = performance.now();
    const [a1, a0, b1, b0] = [a >> 1, a & 1, b >> 1, b & 1].map(gsEnc), P = gsP;
    const xnor = gswNot(P, gswAdd(P, gswAdd(P, a1, b1), gsNeg(gswMul(P, gswAdd(P, a1, a1), b1))));
    const out = gswAdd(P, gswMul(P, a1, gswNot(P, b1)), gswMul(P, gswMul(P, xnor, a0), gswNot(P, b0))), want = a > b ? 1 : 0, got = gswDecrypt(P, out, gsK.v);
    document.getElementById('gsout').textContent = 'Four bits, each locked in a table of ' + P.N + ' x ' + (P.n + 1) + ' numbers. Four multiplications took ' + (performance.now() - t0).toFixed(0) + ' ms. The answer, opened: ' + (got ? 'a is larger' : 'a is not larger') + (got === want ? ', and that is right' : ', and that is wrong') + '. Error ' + gswNoise(P, out, gsK.v, want).toLocaleString('en-US') + ', ' + gsPct(gswNoise(P, out, gsK.v, want)) + ' of what is allowed.';
}
function gsDepth(kind) {
    if (!gsK) gsInit();
    const P = gsP, lines = [];
    if (kind === 'tree') {
        let level = Array.from({ length: 8 }, () => gsEnc(1)), d = 0;
        while (level.length > 1) { const nx = []; for (let i = 0; i < level.length; i += 2) nx.push(gswMul(P, level[i], level[i + 1])); level = nx; d++; const e = gswNoise(P, level[0], gsK.v, 1); lines.push('step ' + d + ' opens as ' + gswDecrypt(P, level[0], gsK.v) + ', error ' + e.toLocaleString('en-US') + ' (' + gsPct(e) + ')'); }
    } else {
        let acc = gsEnc(1);
        for (let i = 1; i <= 7; i++) { acc = gswMul(P, acc, gsEnc(1)); const e = gswNoise(P, acc, gsK.v, 1); lines.push('step ' + i + ' opens as ' + gswDecrypt(P, acc, gsK.v) + ', error ' + e.toLocaleString('en-US') + ' (' + gsPct(e) + ')'); }
    }
    document.getElementById('gsout').textContent = (kind === 'tree' ? 'Eight locked ones, multiplied in pairs: ' : 'Eight locked ones, one after another: ') + lines.join('; ') + '.';
}
'''
demo_html = r'''
<div id="demo">
  a <select id="gsa"><option>0</option><option>1</option><option selected>2</option><option>3</option></select>
  b <select id="gsb"><option>0</option><option selected>1</option><option>2</option><option>3</option></select>
  <button onClick="gsCompare()">Is a larger?</button> <button onClick="gsDepth('tree')">In pairs</button> <button onClick="gsDepth('chain')">One after another</button>
  <p id="gsout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-642-40041-4_5">Homomorphic Encryption from Learning with Errors: Conceptually-Simpler, Asymptotically-Faster, Attribute-Based</a> - Gentry, Sahai and Waters (2013), CRYPTO.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-662-46800-5_24">FHEW: Bootstrapping Homomorphic Encryption in Less Than a Second</a> - Ducas and Micciancio (2015), EUROCRYPT.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/s00145-019-09319-x">TFHE: Fast Fully Homomorphic Encryption over the Torus</a> - Chillotti, Gama, Georgieva and Izabachène (2020), Journal of Cryptology.</li>',
]
page('gsw-homomorphic/index.html', 'Multiplying Encrypted Bits: the GSW Scheme', body, 'cores/gsw-homomorphic.js', demo_js, demo_html, 'gsInit(); gsCompare();', further)
