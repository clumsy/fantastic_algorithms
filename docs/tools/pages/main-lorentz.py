import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Say MISSISSIPPI out loud. There is an echo in it. ISS comes twice in a row, ISS-ISS. And that isn't the only one. SSI-SSI is in there too, and three small ones, S-S, S-S and P-P.</p>
<p>So an echo is a piece of text that is followed at once by exactly the same piece. How do you find all of them, and how do you do it if the text has millions of letters?</p>
<p>That is a question from real life. In our genes there are places where a short piece is repeated again and again, and in each person it is a different number of times. That is how a trace can be matched to a person, and some illnesses come from too many repeats.</p>
<p>If you try each beginning and each length, a text with a million letters has 250 thousand million pieces to look at. With a good idea it takes a computer about a second.</p>
<p>I like it because you only have to hold the text against itself.</p>

<h3 id="shifted">Hold the Text Against Itself</h3>
<p>Write the word on two strips of paper and move the lower one three letters to the right. Where are the same letters above each other?</p>
<table class="steps">
<tbody>
<tr><td>M</td><td>I</td><td>S</td><td>S</td><td>I</td><td>S</td><td>S</td><td>I</td><td>P</td><td>P</td><td>I</td></tr>
<tr><td></td><td></td><td></td><td>M</td><td>I</td><td>S</td><td>S</td><td>I</td><td>S</td><td>S</td><td>I</td></tr>
<tr><td></td><td></td><td></td><td></td><td class="result">=</td><td class="result">=</td><td class="result">=</td><td class="result">=</td><td></td><td></td><td class="result">=</td></tr>
</tbody>
</table>
<p>Four letters in a row agree, I, S, S and I. For an echo of three letters you need <b>three in a row that agree</b>. In four there are two ways to choose them, the first three or the last three. So there are two echoes, ISS-ISS and SSI-SSI. The single letter at the end is too little.</p>
<p>If you move the strip by one letter, you find S-S, S-S and P-P. You would have to do that for every distance. With a million letters that is still far too much.</p>

<h3 id="squares-across-the-middle">Cut in the Middle</h3>
<p>So cut the word in two, MISSI and SSIPPI. Now there are three kinds of echoes. Some lie in the left part, some in the right part, and some lie across the cut. For the two parts you do the same again. Only those across the cut are left.</p>
<img src="img/split.svg" alt="MISSISSIPPI with a dashed cut after the fifth letter; below it the five echoes as pairs of bars; the two orange ones, ISS ISS and SSI SSI, lie across the cut, and the three grey ones lie in one of the parts"/>
<p>And for these you needn't hold the whole strips against each other. It is enough to look <b>right at the cut</b>. For each distance ask two questions. How many letters agree to the right of the cut, and how many to the left?</p>
<table class="steps">
<thead><tr><th>distance</th><th>agree on the left</th><th>on the right</th><th>together</th><th>echoes</th></tr></thead>
<tbody>
<tr><td>1</td><td>0</td><td>0</td><td>0</td><td>none</td></tr>
<tr><td>2</td><td>0</td><td>1</td><td>1</td><td>none</td></tr>
<tr><td>3</td><td>1</td><td>3</td><td>4</td><td class="result">2</td></tr>
<tr><td>4</td><td>0</td><td>0</td><td>0</td><td>none</td></tr>
<tr><td>5</td><td>0</td><td>0</td><td>0</td><td>none</td></tr>
</tbody>
</table>
<p>If the two together make at least the distance, there is an echo. If it is one more, there are two, and so on. If the strip is moved the other way, you find the echoes that lie mostly in the right part. That is the same once more.</p>

<h3 id="how-far-it-agrees">How Do You Know How Far It Agrees?</h3>
<p>You would have to compare letter by letter, and that would again take long. But there is a tool that says for every place in a text how far it agrees with the beginning. It is the <a href="../z-algorithm/index.html">Z-algorithm</a>, and it walks through the text only once.</p>
<p>So you run it over the two parts, forwards and backwards. After that each of the two questions is answered by looking it up.</p>
<p>That makes one walk for each cut. Then there are two halves, four quarters, eight eighths. Each time all pieces together are as long as the text. For a million letters you halve twenty times. So it is about twenty walks and not a million.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what kind of repeat you are looking for:</p>
<ul>
<li><b>Every piece that comes twice in a row.</b> Take this.</li>
<li><b>A text up to a few thousand letters.</b> Then simply move the strip by every distance. That is easier to write, and quick enough.</li>
<li><b>Does the whole text consist of repeats, as in ABABAB?</b> For that <a href="../kmp/index.html">one look at the borders</a> will do.</li>
<li><b>Pieces that come again anywhere, not right behind.</b> Take a <a href="../suffix-array/index.html">sorted list of all endings</a>.</li>
<li><b>Pieces that read the same backwards.</b> See <a href="../manacher/index.html">palindromes</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>There can be terribly many.</b> A text of a thousand A has a quarter of a million echoes. So don't write them down one by one. Say "from here to there, all with length 5".</p>
<p><b>Count none twice.</b> An echo that ends exactly at the cut belongs to the left part. Decide that once and for all.</p>
<p><b>Upper and lower case, spaces.</b> For a computer "Iss" and "iss" are different. Make everything the same first.</p>
<p><b>Real texts have mistakes.</b> In genes the second piece is often slightly different. Then this isn't enough, and you need a way that allows a few errors.</p>
<p>Michael Main and Richard Lorentz published it in 1984. In books an echo is called a square, because it is a word times itself. By the way, with three letters you can write a text of any length without a single echo.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>echoes(text) {
  if it has fewer than two letters: done
  cut it in the middle into L and R
  echoes(L)
  echoes(R)
  prepare with the Z-algorithm how far things agree
  for each distance d up to the length of L {
    left <- how far the end of L agrees with
            what stands d letters before
    right <- how far R agrees with
             what stands d letters before
    if left + right >= d: report them
        # at most d - 1 of them on the left
  }
  the same with the strip moved the other way
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type in a word. Below it each echo is drawn as two bars side by side. Try your own name, or BONBON and COUSCOUS. Then press the last button. In this long text there isn't a single echo. Can you add a letter without making one?</p>
'''
demo_js = ESC + r'''

function mlRun() {
    const s = document.getElementById('mls').value.slice(0, 40), out = document.getElementById('mlfig');
    const sq = squares(s), n = s.length, C = Math.min(26, Math.floor(440 / Math.max(1, n)));
    const shown = sq.slice(0, 40), H = 46 + shown.length * 12;
    let svg = '<svg viewBox="0 0 480 ' + H + '" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the word with its echoes">';
    s.split('').forEach((ch, k) => svg += '<rect x="' + (20 + k * C) + '" y="6" width="' + C + '" height="24" fill="none" stroke="#999999"/><text x="' + (20 + k * C + C / 2) + '" y="23" text-anchor="middle" font-size="' + Math.min(14, C) + '">' + escapeHtml(ch) + '</text>');
    const COL = ['blue', 'darkorange', 'purple', 'teal', 'brown', 'deeppink'];
    shown.forEach(([i, l], k) => { const y = 38 + k * 12, c = COL[l % 6]; svg += '<rect x="' + (21 + i * C) + '" y="' + y + '" width="' + (l * C - 2) + '" height="8" fill="' + c + '" fill-opacity="0.35" stroke="' + c + '"/><rect x="' + (21 + (i + l) * C) + '" y="' + y + '" width="' + (l * C - 2) + '" height="8" fill="' + c + '" fill-opacity="0.35" stroke="' + c + '"/>'; });
    out.innerHTML = svg + '</svg>';
    const naive = squaresNaive(s).length;
    document.getElementById('mlnote').textContent = (sq.length === 0 ? 'There is no echo in it.' : sq.length === 1 ? 'There is one echo.' : 'There are ' + sq.length + ' echoes' + (sq.length > 40 ? ', and the first 40 are drawn' : '') + '.') + (naive === sq.length ? '' : ' BUT TRYING EVERYTHING FINDS ' + naive + '.') + (sq.length ? ' The longest is "' + s.slice(sq.reduce((b, x) => x[1] > b[1] ? x : b)[0], sq.reduce((b, x) => x[1] > b[1] ? x : b)[0] + 2 * sq.reduce((b, x) => x[1] > b[1] ? x : b)[1]) + '".' : '');
}
function mlSet(kind) {
    let w = '';
    if (kind === 'run') w = 'aaaaaaaaaaaa';
    if (kind === 'fib') { let a = 'b', b = 'a'; while (b.length < 34) [a, b] = [b, b + a]; w = b.slice(0, 34); }
    if (kind === 'tm') { let t = '0'; while (t.length < 32) t += t.split('').map(c => c === '0' ? '1' : '0').join(''); w = t; }
    if (kind === 'sf') { let t = '0'; while (t.length < 40) t += t.split('').map(c => c === '0' ? '1' : '0').join(''); for (let i = 0; i + 1 < t.length && w.length < 36; i++) w += t[i] === t[i + 1] ? 'a' : t[i] === '0' ? 'b' : 'c'; }
    document.getElementById('mls').value = w; mlRun();
}
'''
demo_html = r'''
<div id="demo">
  <p><label>word <input id="mls" value="mississippi" maxlength="40" size="34" oninput="mlRun()" /></label></p>
  <p><button onClick="mlSet('run')">only a</button> <button onClick="mlSet('fib')">many echoes</button> <button onClick="mlSet('tm')">never three times</button> <button onClick="mlSet('sf')">no echo at all</button></p>
  <div id="mlfig"></div>
  <p id="mlnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0196-6774(84)90021-X">An O(n log n) Algorithm for Finding All Repetitions in a String</a> - Main and Lorentz (1984).</li>',
]
page('main-lorentz/index.html', 'Main-Lorentz: Finding All Squares', body, 'cores/main-lorentz.js', demo_js, demo_html, 'mlRun();', further)
