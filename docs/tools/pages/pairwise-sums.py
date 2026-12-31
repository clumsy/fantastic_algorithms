import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Three children want to know what they weigh. But the scale starts only at $50$ kg. So they step on it in pairs, and it shows $50$, $54$ and $60$.</p>
<p>Add the three numbers, and you get $164$. That counts every child twice, so all three together weigh $82$. Take away each pair, and you have $32$, $28$ and $22$. Done.</p>
<p>Now take five children, and nobody has written down who was on the scale. You have ten numbers on a slip of paper and nothing else. Can you still find out what each of them weighs?</p>
<p>You can, and it is a nice riddle for a train journey. A similar one is serious work. Biologists cut a long molecule into pieces and measure only how long the pieces are. From that they want to know where the cuts were.</p>
<p>I like it because one number on the slip always gives itself away.</p>

<h3 id="from-pairwise-sums">Five Parcels</h3>
<p>Let us take parcels, because then the numbers are smaller. Five parcels were weighed in pairs. The slip says, in order:</p>
$$8, \; 11, \; 13, \; 17, \; 19, \; 22, \; 23, \; 25, \; 28, \; 34$$
<p>Call the parcels from the lightest to the heaviest $a, b, c, d, e$.</p>
<p><b>Two numbers give themselves away.</b> The smallest is $a + b = 8$. The next is $a + c = 11$. After that it is open. $b + c$ is somewhere on the list, but you don't know where.</p>
<p><b>So guess.</b> Say $b + c = 13$. Now you have three pairs of three parcels, and that is the riddle of the children. All three together weigh $(8 + 11 + 13) / 2 = 16$. So $a = 3$, $b = 5$ and $c = 8$.</p>
<p>Cross off $8$, $11$ and $13$. From now on it goes by itself:</p>
<table class="steps">
<thead><tr><th>smallest left</th><th>must be</th><th>so</th><th>cross off</th></tr></thead>
<tbody>
<tr><td>17</td><td>a + d</td><td class="result">d = 14</td><td>17, 19, 22</td></tr>
<tr><td>23</td><td>a + e</td><td class="result">e = 20</td><td>23, 25, 28, 34</td></tr>
</tbody>
</table>
<p>Nothing is left, and nothing was missing. The parcels weigh $3$, $5$, $8$, $14$ and $20$.</p>
<p><b>Why must the smallest one belong to $a$?</b> A new parcel together with the lightest one is always lighter than with any other.</p>

<h3 id="wrong-guesses">How You Notice a Wrong Guess</h3>
<p>Suppose that you had guessed $b + c = 17$. Then $a = 1$, $b = 7$ and $c = 10$. Cross off $8$, $11$ and $17$. The smallest left is $13$, so $d = 12$. You need $12 + 7 = 19$ and $12 + 10 = 22$, and both are there. So far so good.</p>
<p>Now the smallest is $23$, so $e = 22$. You need $22 + 7 = 29$. <b>There is no $29$ on the slip.</b> So the guess was wrong. Go back and try the next one.</p>
<p>For $n$ parcels there are only $n - 2$ guesses. So even for hundreds of parcels a computer needs no time at all.</p>

<h3 id="two-answers">Can There Be Two Answers?</h3>
<p>Nearly never. But look at $0, 2, 3, 3$ and at $1, 1, 2, 4$. Both give the pairs $2, 3, 3, 5, 5, 6$. So from this slip nobody can tell which it was.</p>
<p>John Selfridge and Ernst Straus proved in 1958 that this can happen only for $2, 4, 8, 16$ parcels and so on. For five, six or seven there is always at most one answer. Why just the powers of two? That is hard to see, and it is one of those small wonders.</p>

<h3 id="the-turnpike-problem">Villages Along a Road</h3>
<p>Now the serious riddle. Four villages lie along a road. You know all distances between them, but not which belongs to whom. They are $2, 3, 5, 7, 8, 10$.</p>
<p>The largest is $10$. So the first village is at $0$ and the last at $10$. The next is $8$. It must be the distance of some village from one of the two ends. So this village is at $8$ or at $2$. That is the same thing seen from the other side, so take $2$:</p>
<img src="img/turnpike.svg" alt="four villages on a road at 0, 2, 7 and 10 with arcs for their six distances 2, 3, 5, 7, 8 and 10; the distance 8 from the village at 2 to the end is red"/>
<p>Cross off $8$ and $2$. Left are $3, 5, 7$. The largest is $7$. So the last village is at $7$ or at $3$. At $3$ it would be $1$ away from the village at $2$, and there is no $1$. So it is at $7$. Check: $7$, $5$ and $3$. Everything fits.</p>
<p><b>Here you have to choose at every village</b>, and not only once. Usually one of the two choices fails at once. But there are nasty lists where both look good for a long time. Nobody knows a method that is always fast, and nobody can prove that there is none.</p>
<p>This is just what happens with a molecule. An enzyme cuts it at certain places, and you measure the lengths of the pieces between them.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Real scales aren't exact.</b> If a number may be a little off, you can't simply cross it off. Then look for one that is close enough, and be ready to go back more often.</p>
<p><b>Equal numbers.</b> If $5$ is on the slip twice, cross off only one of them each time.</p>
<p><b>Halves.</b> If $(8 + 11 + 13) / 2$ isn't a whole number but all weights are, the guess was wrong. That saves time.</p>
<p><b>The road can be turned round</b>, and it can begin anywhere. Distances never tell you that. Even apart from this there may be two answers, such as $0, 1, 4, 10, 12, 17$ and $0, 1, 8, 11, 13, 17$.</p>
<p>In books the riddle with the road is called the turnpike problem, after the old roads where you had to pay at every gate.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>parcels(slip) {                 # in order
  for each guess g from the 3rd number on {
    a <- (slip[1] + slip[2] - g) / 2
    found <- a
    rest <- slip
    while parcels are missing {
      x <- the smallest in rest - a
      for each y in found:
        cross x + y off rest;
        if it isn't there: next guess
      add x to found
    }
    if rest is empty: output found
  }
}

villages(list) {
  w <- the largest, cross it off
  found <- 0, w
  place():
    if list is empty: output found
    d <- the largest in list
    for each y in d, w - d:
      if all distances from y to found
         are in list {
        cross them off, add y
        place()
        put everything back
      }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Write a few weights. The page makes the slip with all pairs, mixes it, and finds the weights again. It does the same with the distances. The two buttons show slips with two answers.</p>
'''
demo_js = ESC + r'''

function psRun() {
    const out = document.getElementById('psout'), v = document.getElementById('psin').value.trim().split(/[\s,]+/).filter(Boolean).map(Number);
    if (v.length < 3 || v.length > 40 || v.some(x => !Number.isInteger(x) || Math.abs(x) > 1e6)) { out.textContent = 'Write 3 to 40 whole numbers between -1,000,000 and 1,000,000.'; return; }
    const S = pairSums(v), shuffled = S.slice().sort(() => Math.random() - 0.5), back = fromPairSums(shuffled);
    const lo = Math.min(...v), P = [...new Set(v.map(x => x - lo))].sort((a, b) => a - b), D = distances(P), T = (P.length > 1 ? turnpike(D.slice().sort(() => Math.random() - 0.5)) : []).map(t => { const w = t[t.length - 1], m = t.map(x => w - x).reverse(); return m.join() === P.join() ? m : t; });
    const list = (xs, k = 30) => xs.slice(0, k).join(', ') + (xs.length > k ? ', …' : '');
    out.innerHTML = [
        'Pairwise sums, shuffled: ' + list(shuffled) + ' (' + S.length + ').',
        back.length === 1 ? 'Rebuilt from them: ' + back[0].join(', ') + '.' : back.length + ' sets have these sums: ' + back.map(b => '{' + b.join(', ') + '}').join(' and ') + '.',
        'Distinct points shifted to start at 0: ' + P.join(', ') + '. Their distances: ' + list(D) + '.',
        T.length === 1 ? 'Rebuilt from the distances (up to mirror image): ' + T[0].join(', ') + '.' : T.length + ' sets have these distances (up to mirror image): ' + T.map(b => '{' + b.join(', ') + '}').join(' and ') + '.'
    ].map(escapeHtml).join('<br/>');
}
function psPick(v) { document.getElementById('psin').value = v; psRun(); }
'''
demo_html = r'''
<div id="demo">
  weights <input id="psin" value="3 5 8 14 20" size="30"/> <button onClick="psRun()">Find them again</button>
  <button onClick="psPick('0 2 3 3')">Two answers for the pairs</button> <button onClick="psPick('0 1 4 10 12 17')">Two answers for the road</button>
  <p id="psout" style="overflow-wrap: anywhere;"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.2140/pjm.1958.8.847">On the Determination of Numbers by Their Sums of a Fixed Order</a> - Selfridge and Straus (1958), Pacific Journal of Mathematics.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/98524.98598">Reconstructing Sets from Interpoint Distances</a> - Skiena, Smith and Lemke (1990), Symposium on Computational Geometry.</li>',
 '<li><a rel="external" href="https://naverniouk.com/tools/">Igor Naverniouk\'s code archive</a> - pairsums.cpp, tested on UVa 10202 and TopCoder SRM 182.</li>',
]
page('pairwise-sums/index.html', 'Rebuilding a Set from Its Pairwise Sums', body, 'cores/pairwise-sums.js', demo_js, demo_html, 'psRun();', further)
