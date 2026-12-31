import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>I am thinking of two numbers. Together they are 10, and the first is 4 more than the second. You have them at once: 7 and 3. <b>So sum and difference tell you everything,</b> only in another way.</p>
<p>What is that good for? Some things are laborious with the numbers themselves and quite easy with sum and difference. Then you go across, do it there, and come back.</p>
<p>That is the case with lamps and switches, for example. Somebody presses switches at random, a thousand times. How likely is it that the lamp is on in the end? With a hundred lamps and many kinds of switches that gets confusing. With sums and differences it stays a few lines.</p>
<p>It is used to look into ciphers and see whether they give something away. And in 1971 the space probe Mariner 9 sent its pictures of Mars in this way, so that a wrong dot now and then did no harm.</p>
<p>I like it because there is nothing in it but adding and subtracting. So nothing is ever rounded.</p>

<h3 id="one-lamp">One Lamp and Ten Cards</h3>
<p>A lamp is off. In a bag are ten cards. On seven it says "leave it", and on three "press the switch". You draw one, do what it says, and put it back. Then you draw once more. In how many of the 100 cases is the lamp off afterwards?</p>
<p>You can count it directly. It is off if you leave it twice or press twice, so 7 times 7 and 3 times 3, that is 58. In the other 42 it is on.</p>
<p>And now with sum and difference:</p>
<table class="steps words">
<thead><tr><th></th><th>off</th><th>on</th></tr></thead>
<tbody>
<tr><td>the cards</td><td>7</td><td>3</td></tr>
<tr><td>sum and difference</td><td>10</td><td>4</td></tr>
<tr><td>each times itself, for two draws</td><td>100</td><td>16</td></tr>
<tr><td>sum and difference again</td><td>116</td><td>84</td></tr>
<tr><td>halve</td><td class="result">58</td><td class="result">42</td></tr>
</tbody>
</table>
<p>With two draws that isn't worth it. But draw three times. Then you only take 10 · 10 · 10 and 4 · 4 · 4 in the middle, and get 532 and 468. It is just as easy for a thousand draws. You see at once, too, that it gets more and more even. The 4 falls further and further behind the 10.</p>

<h3 id="why-it-works">Why Is That Right?</h3>
<p>Say one bag has <i>a</i> cards for leaving and <i>b</i> for pressing, and another has <i>c</i> and <i>d</i>. The lamp stays off in <i>ac</i> + <i>bd</i> cases, and it is on in <i>ad</i> + <i>bc</i>.</p>
<ul>
<li>The <b>sum</b> of the two is (<i>a</i> + <i>b</i>) · (<i>c</i> + <i>d</i>).</li>
<li>The <b>difference</b> is (<i>a</i> − <i>b</i>) · (<i>c</i> − <i>d</i>).</li>
</ul>
<p>Multiply it out, and you see it. So instead of four products you need only two, one for the sums and one for the differences.</p>

<h3 id="one-butterfly-per-bit">Two Lamps</h3>
<p>Now there are a left and a right lamp, and four kinds of cards: 4 say "nothing", 3 "right", 2 "left" and 1 "both". Do the same as before, <b>first for the right lamp and then for the left</b>. Each time, two numbers that differ only in this one lamp make a pair:</p>
<img src="img/rounds.svg" alt="the numbers 4, 3, 2, 1 for nothing, right, left and both; after the round for the right lamp 7, 1, 3, 1, and after the round for the left one 10, 2, 4, 0; blue lines lead to the sums and orange ones to the differences"/>
<p>Each of these numbers has a meaning. The 10 are all cards. The 4 says that four more cards leave the left lamp alone than press it. And the 0 says that both lamps get a change of the same kind just as often as a different one.</p>
<p>The rest goes as before. Take each times itself: 100, 4, 16 and 0. Do both rounds again, and divide by 4, since there are four numbers. That gives 30, 28, 22 and 20 of 100 cases.</p>

<h3 id="xor-convolution">What Do You Save?</h3>
<p>With ten lamps there are 1,024 kinds of cards. If you combine each with each, that is a million products. Here there are ten rounds with 1,024 numbers each, there and back again, so about thirty thousand steps.</p>
<p>With twenty lamps it is a million kinds. My computer needs less than a tenth of a second for that. Each with each would take it a quarter of an hour.</p>
<p>It works for everything in which <b>twice the same thing cancels out</b>. The piles in the <a href="../sprague-grundy/index.html">game of Nim</a> are like that too. So you can count for how many of all beginnings the first player has lost.</p>

<h3 id="the-walsh-spectrum">Can It Be Guessed?</h3>
<p>There is a second use. A machine has four switches and a lamp, and you don't know how it works inside. You try a simple guess: the lamp is on whenever <b>an odd number of these switches</b> is on, say of the first and the third. How often is that right?</p>
<p>There are 16 such guesses. This method checks all of them at once. Write a 1 where the lamp is off and a −1 where it is on, and do the rounds. Then each number says how much more often a guess is right than wrong.</p>
<p>A good cipher mustn't have any good guess. In AES, which protects most of the internet, the best one is right in 144 of 256 cases. By just tossing a coin you get 128. In an older cipher, DES, it was more. In 1994 Mitsuru Matsui used that to break it, with twelve computers in fifty days.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>The question is what happens when two things come together:</p>
<ul>
<li><b>Twice the same cancels out,</b> as with switches. Take this.</li>
<li><b>They add up,</b> as with two dice. Then take the <a href="../fft/index.html">fast Fourier transform</a>.</li>
<li><b>What is there once stays there,</b> as with stamps in a book. Then take <a href="../subset-convolution/index.html">sums over all parts</a>. There the pair becomes <i>a</i> and <i>a</i> + <i>b</i>.</li>
<li><b>There are only a few kinds.</b> Then combine each with each. That is shorter to write.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Divide only at the end,</b> once, by how many numbers there are.</p>
<p><b>There have to be 2, 4, 8, 16 and so on.</b> If a kind of card doesn't exist, put a 0 there.</p>
<p><b>The right pairs.</b> They aren't always neighbours. In the round for the left lamp, "nothing" goes with "left", and "right" with "both".</p>
<p><b>The numbers get large.</b> With many draws, work with remainders or with shares instead of cards, so 0.7 and 0.3.</p>
<p>It is named after Jacques Hadamard and Joseph Walsh, who studied such patterns of plus and minus in 1893 and 1923.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>rounds(f) {               # f has 2, 4, 8, ... numbers
  for each lamp {
    for each pair i, j that differs only in it {
      a <- f[i];  b <- f[j]     # j is the one with it
      f[i] <- a + b
      f[j] <- a - b
    }
  }
}

after_draws(cards, k) {
  f <- rounds(cards)
  each number in f to the power k
  f <- rounds(f)
  divide each number by how many there are
  return f
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Four kinds of cards for two lamps: nothing, right, left and both. Draw twice, and then ten times. Does it get even? Then try 7 and 3 for a single lamp, or eight numbers for three lamps. Below you can see how well a machine with switches can be guessed. Each bar is one guess. A long one is a good one, and if it points down, the opposite is right.</p>
'''
demo_js = ESC + r'''

const WH_FN = { majority: 'e8', bent: '7888', parity: '6996', random: null, aes: 'aes' };
function whAesBit() {
    const s = []; let p = 1, q = 1;
    do { p = p ^ ((p << 1) & 0xff) ^ (p & 0x80 ? 0x1b : 0); q ^= q << 1; q ^= q << 2; q ^= q << 4; q &= 0xff; if (q & 0x80) q ^= 0x09; s[p] = (q ^ ((q << 1) | (q >> 7)) & 0xff ^ ((q << 2) | (q >> 6)) & 0xff ^ ((q << 3) | (q >> 5)) & 0xff ^ ((q << 4) | (q >> 4)) & 0xff ^ 0x63) & 0xff; } while (p !== 1);
    s[0] = 0x63; return s;
}
function whDraw() {
    const out = document.getElementById('whbag'), c = document.getElementById('whcards').value.split(/[\s,]+/).filter(Boolean).map(Number), k = +document.getElementById('whk').value, N = c.length, all = c.reduce((s, v) => s + v, 0);
    if (N < 2 || N > 16 || (N & (N - 1)) || c.some(v => !Number.isInteger(v) || v < 0) || !all) { out.innerHTML = '<p>Type in 2, 4, 8 or 16 whole numbers, one for each kind of card.</p>'; return; }
    if (!(k >= 1) || N * all ** k > 2 ** 53) { out.innerHTML = '<p>The numbers get too large. Take fewer cards or fewer draws.</p>'; return; }
    const n = Math.log2(N), f = fwht(c.slice()), g = f.map(v => v ** k), h = ifwht(g.slice()), num = v => v.toLocaleString();
    const name = i => n === 1 ? ['nothing', 'the lamp'][i] : n === 2 ? ['nothing', 'right', 'left', 'both'][i] : i ? 'lamp ' + [...Array(n).keys()].filter(b => i >> b & 1).map(b => b + 1).join(' and ') : 'nothing';
    out.innerHTML = '<div style="overflow-x: auto;"><table class="trace"><tr><th>changes</th><th>after ' + (n === 1 ? 'the round' : n + ' rounds') + '</th><th>for ' + k + (k === 1 ? ' draw' : ' draws') + '</th><th>and back</th><th>share</th></tr>' +
        c.map((v, i) => '<tr><td>' + name(i) + '</td><td>' + num(f[i]) + '</td><td>' + num(g[i]) + '</td><td>' + num(h[i]) + '</td><td>' + (100 * h[i] / all ** k).toFixed(1) + '%</td></tr>').join('') + '</table></div>';
}
function whRun() {
    const txt = document.getElementById('whin').value.trim().toLowerCase(), out = document.getElementById('whout');
    let n, f;
    if (txt === 'aes') { const S = whAesBit(); n = 8; f = x => S[x] & 1; }
    else {
        if (!/^[0-9a-f]+$/.test(txt) || txt.length > 64 || (txt.length & (txt.length - 1))) { out.textContent = 'A machine is written as 1, 2, 4, 8, 16, 32 or 64 of the digits 0 to 9 and a to f. Each digit says for four positions of the switches whether the lamp is on.'; return; }
        const bits = []; for (let i = txt.length - 1; i >= 0; i--) { const d = parseInt(txt[i], 16); for (let b = 0; b < 4; b++) bits.push(d >> b & 1); }
        n = Math.log2(bits.length); f = x => bits[x];
    }
    const W = walshSpectrum(f, n), N = W.length, top = N, H = 150, bw = Math.min(30, 460 / N);
    let svg = '<svg viewBox="0 0 ' + (N * bw + 20) + ' ' + (2 * H + 20) + '" width="' + (N * bw + 20) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="how good each guess is">';
    svg += '<line x1="10" y1="' + (H + 10) + '" x2="' + (N * bw + 10) + '" y2="' + (H + 10) + '" stroke="gray"/>';
    W.forEach((v, a) => { const h = Math.abs(v) / top * H; svg += '<rect x="' + (10 + a * bw + 0.5) + '" y="' + (v >= 0 ? H + 10 - h : H + 10) + '" width="' + Math.max(0.5, bw - 1) + '" height="' + h + '" fill="' + (v >= 0 ? 'blue' : 'darkorange') + '"/>'; });
    svg += '</svg>';
    const m = Math.max(...W.map(Math.abs)), best = W.findIndex(v => Math.abs(v) === m), on = [...Array(n).keys()].filter(b => best >> b & 1).map(b => b + 1), names = on.length > 1 ? on.slice(0, -1).join(', ') + ' and ' + on[on.length - 1] : on[0];
    out.innerHTML = svg + '<p>' + escapeHtml('There are ' + n + ' switches and ' + N + ' guesses. One of the best: the lamp is ' + (!on.length ? 'always ' + (W[best] > 0 ? 'off' : 'on') : on.length === 1 ? (W[best] > 0 ? 'on' : 'off') + ' when switch ' + names + ' is on' : 'on when an ' + (W[best] > 0 ? 'odd' : 'even') + ' number of the switches ' + names + ' is on') + '. That is right in ' + (N + m) / 2 + ' of ' + N + ' cases. By tossing a coin it would be ' + N / 2 + '.') + '</p>';
}
function whPick(k) { const v = WH_FN[k]; document.getElementById('whin').value = v === null ? Array.from({ length: 16 }, () => Math.floor(Math.random() * 16).toString(16)).join('') : v; whRun(); }
'''
demo_html = r'''
<div id="demo">
  <label>cards <input id="whcards" value="4 3 2 1" size="16" oninput="whDraw()"/></label> <label>draws <input type="number" id="whk" value="2" min="1" max="20" style="width: 4em;" oninput="whDraw()"/></label>
  <div id="whbag"></div>
  <label>machine <input id="whin" value="7888" size="20"/></label> <button onClick="whRun()">Check all guesses</button>
  <button onClick="whPick('majority')">Two of three</button> <button onClick="whPick('parity')">Very easy to guess</button>
  <button onClick="whPick('bent')">As hard as possible</button> <button onClick="whPick('random')">Six switches, at random</button> <button onClick="whPick('aes')">Out of the cipher AES</button>
  <div id="whout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/algebra/fft.html">Fast Fourier Transform</a> - cp-algorithms; the Walsh-Hadamard transform and the bitwise convolutions are a standard section of contest notebooks such as <a rel="external" href="https://github.com/kth-competitive-programming/kactl/blob/main/content/numerical/FastSubsetTransform.h">KACTL\'s FastSubsetTransform</a>.</li>',
 '<li><a rel="external" href="https://doi.org/10.2307/2387224">A Closed Set of Normal Orthogonal Functions</a> - Walsh (1923), American Journal of Mathematics.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/3-540-48285-7_33">Linear Cryptanalysis Method for DES Cipher</a> - Matsui (1994), EUROCRYPT 1993.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0097-3165(76)90024-8">On "Bent" Functions</a> - Rothaus (1976), Journal of Combinatorial Theory A.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-662-04722-4">The Design of Rijndael</a> - Daemen and Rijmen (2002), on choosing the S-box against linear and differential cryptanalysis.</li>',
]
page('walsh-hadamard/index.html', 'Walsh-Hadamard Transform', body, 'cores/walsh-hadamard.js', demo_js, demo_html, 'whDraw(); whRun();', further)
