import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Somebody has done a long calculation for you and hands you the result. Is it right? You could do it all again. But then you wouldn't have needed them.</p>
<p>For one important kind of calculation it is far cheaper to check than to do it. You ask a random question that both the task and the result can answer. If the two answers differ, there is certainly a mistake. If they agree, you ask again. After twenty questions hardly any doubt is left.</p>
<p>It is about multiplying large tables of numbers, which are called matrices. Weather forecasts do that, and so do language models. With a thousand rows it takes a thousand million multiplications. Checking takes three million for each question.</p>
<p>I like it because it is just what a good teacher does. She doesn't work it all out again. She asks one question that shows her whether you have understood it.</p>

<h3 id="one-random-vector">Three Families, Three Shops</h3>
<p>Three families have a shopping list, and three shops have their prices. On the left you see how much of each thing they buy, on the right what one piece costs:</p>
<table class="steps">
<thead><tr><th></th><th>bread</th><th>milk</th><th>eggs</th></tr></thead>
<tbody>
<tr><td>Ann</td><td>2</td><td>1</td><td>0</td></tr>
<tr><td>Bob</td><td>1</td><td>3</td><td>1</td></tr>
<tr><td>Cleo</td><td>0</td><td>2</td><td>4</td></tr>
</tbody>
</table>
<table class="steps">
<thead><tr><th></th><th>shop 1</th><th>shop 2</th><th>shop 3</th></tr></thead>
<tbody>
<tr><td>bread</td><td>2</td><td>3</td><td>4</td></tr>
<tr><td>milk</td><td>1</td><td>2</td><td>1</td></tr>
<tr><td>eggs</td><td>3</td><td>2</td><td>2</td></tr>
</tbody>
</table>
<p>What would each family pay in each shop? Somebody has worked it out:</p>
<table class="steps">
<thead><tr><th></th><th>shop 1</th><th>shop 2</th><th>shop 3</th></tr></thead>
<tbody>
<tr><td>Ann</td><td>5</td><td>8</td><td>9</td></tr>
<tr><td>Bob</td><td>8</td><td>11</td><td>10</td></tr>
<tr><td>Cleo</td><td>14</td><td>12</td><td>10</td></tr>
</tbody>
</table>
<p>Is that right? Working it out took $27$ multiplications. We don't want to repeat them. So throw a coin for each shop, whether it takes part. Say shop $1$ and shop $3$ do. <b>Now ask what each family would pay if it bought everything in both shops.</b></p>
<p>First add up the prices of the two shops. Bread is $2 + 4 = 6$, milk $1 + 1 = 2$ and eggs $3 + 2 = 5$. With these work out what each family pays. Then add up the same two columns of the finished table:</p>
<table class="steps words">
<thead><tr><th></th><th>from the prices</th><th>from the table</th></tr></thead>
<tbody>
<tr><td>Ann</td><td>2 · 6 + 1 · 2 = 14</td><td>5 + 9 = 14</td></tr>
<tr><td>Bob</td><td>1 · 6 + 3 · 2 + 1 · 5 = 17</td><td class="result">8 + 10 = 18</td></tr>
<tr><td>Cleo</td><td>2 · 2 + 4 · 5 = 24</td><td>14 + 10 = 24</td></tr>
</tbody>
</table>
<p>For Bob it doesn't agree. So there is a mistake in his row. In shop $3$ he would really pay $9$ and not $10$.</p>

<h3 id="why-one-half">And If the Coin Falls Badly?</h3>
<p>If only shops $1$ and $2$ had taken part, everything would have agreed. The mistake is in the third column, and we wouldn't have looked at it. So one question isn't enough.</p>
<p>How often do you miss a mistake? Think of the coin for shop $3$ only, and leave the others as they are. With this shop Bob's sum is one too high, without it isn't. The two results are different, so both can't be right. <b>In at least half of the cases you notice something.</b></p>
<p>That is true for any mistake, even if there are many of them. And with each new question the doubt is halved:</p>
<table class="steps">
<thead><tr><th>questions</th><th>1</th><th>2</th><th>5</th><th>10</th><th>20</th></tr></thead>
<tbody>
<tr><td>you miss it once in</td><td>2</td><td>4</td><td>32</td><td>1,024</td><td class="result">1,048,576</td></tr>
</tbody>
</table>
<p>There is no false alarm. If the table is right, everything always agrees, whatever the coin says.</p>

<h3 id="how-much">How Much Does It Save?</h3>
<p>With three families nothing. But with a table of a thousand by a thousand my computer took $857$ thousandths of a second to multiply. Twenty questions took $93$. The larger the table, the greater the difference, because ten times as many rows mean a thousand times as much work for multiplying, but only a hundred times for a question.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>The idea works wherever a result can answer random questions:</p>
<ul>
<li><b>Someone has multiplied large tables, and you want to be sure.</b> Take this.</li>
<li><b>Are two large files the same?</b> Then compare one short number for each. See <a href="../rabin-karp/index.html">one number for a piece of text</a>.</li>
<li><b>Do two long formulas mean the same?</b> Put a random number in for $x$ in both.</li>
<li><b>Was a whole calculation done properly on somebody else's computer?</b> There are proofs for that which are built from many such questions. The simplest is <a href="../zero-knowledge/index.html">here</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Always throw new coins.</b> If you ask the same question twenty times, you are no wiser than after once.</p>
<p><b>Don't just take all shops.</b> If Bob is one too high in shop $1$ and one too low in shop $3$, that cancels out. Without coins you would miss such a mistake for ever.</p>
<p><b>Nobody may know the coins beforehand.</b> Whoever knows them can place a mistake where you won't look.</p>
<p><b>Decimal numbers.</b> They get rounded, so the two sides never agree exactly. Allow a small difference, but not a large one.</p>
<p>Rūsiņš Freivalds found it in 1977. He was one of the first to show that a program with coins can be quicker than any known one without.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>is_it_right(A, B, C, questions) {
  repeat that many times {
    x <- for each column of C a coin, 0 or 1
    y <- B * x                  # prices together
    if A * y isn't C * x
      return "certainly wrong"
  }
  return "right, almost certainly"
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>The page multiplies two large random tables and then changes one single number in the result. After how many questions is that noticed? With the other button $500$ questions are asked one by one, and you see how many of them notice something.</p>
'''
demo_js = ESC + r'''

let fv = null;
function fvBuild() {
    const n = Math.max(2, Math.min(800, parseInt(document.getElementById('fvn').value, 10) || 300));
    const R = () => Array.from({ length: n }, () => Array.from({ length: n }, () => Math.floor(Math.random() * 21) - 10));
    const A = R(), B = R();
    let t = performance.now(); const C = matMul(A, B); const tm = performance.now() - t;
    fv = { n, A, B, C, tm, wrong: null };
    if (document.getElementById('fvwrong').checked) { const i = Math.floor(Math.random() * n), j = Math.floor(Math.random() * n); C[i][j] += 1; fv.wrong = [i, j]; }
    fvCheck();
}
function fvCheck() {
    if (!fv) return;
    const st = { rounds: 0 }, t = performance.now(), r = freivalds(fv.A, fv.B, fv.C, 20, st), tc = performance.now() - t;
    document.getElementById('fvout').innerHTML = '<p>Multiplying the two tables with ' + fv.n + ' rows took ' + fv.tm.toFixed(1) + ' thousandths of a second. ' +
        (fv.wrong ? 'Then the number in row ' + (fv.wrong[0] + 1) + ' and column ' + (fv.wrong[1] + 1) + ' was made larger by 1. ' : 'Nothing was changed. ') +
        'After ' + st.rounds + ' question' + (st.rounds > 1 ? 's' : '') + ' and ' + tc.toFixed(1) + ' thousandths of a second it is clear that the result is <b>' + (r.equal ? 'right, almost certainly' : 'wrong') + '</b>' +
        (r.equal ? '' : '. It showed in row ' + (r.row + 1)) + '.</p>';
}
function fvRate() {
    if (!fv || !fv.wrong) { document.getElementById('fvout').innerHTML = '<p>For that there has to be a mistake. Tick the box and multiply once more.</p>'; return; }
    let caught = 0; const trials = 500;
    for (let t = 0; t < trials; t++) if (!freivalds(fv.A, fv.B, fv.C, 1).equal) caught++;
    document.getElementById('fvout').innerHTML += '<p>Of ' + trials + ' single questions ' + caught + ' noticed the mistake, ' + (100 * caught / trials).toFixed(1) + ' percent.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>rows <input type="number" id="fvn" value="300" min="2" max="800" style="width: 5em;" /></label>
  <label><input type="checkbox" id="fvwrong" checked /> with one mistake</label>
  <button onClick="fvBuild()">Multiply and check</button>
  <button onClick="fvRate()">500 single questions</button>
  <div id="fvout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Freivalds%27_algorithm">Freivalds\' algorithm</a> - Wikipedia; the original is Freivalds\' 1977 IFIP paper, "Probabilistic machines can use less running time".</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/322217.322225">Fast Probabilistic Algorithms for Verification of Polynomial Identities</a> - Schwartz (1980), the polynomial version.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/3-540-09519-5_73">Probabilistic Algorithms for Sparse Polynomials</a> - Zippel (1979), the same lemma found independently.</li>',
]
page('freivalds/index.html', "Freivalds' Algorithm", body, 'cores/freivalds.js', demo_js, demo_html, 'fvBuild();', further)
