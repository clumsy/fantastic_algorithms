import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have a coin and want to choose fairly between three restaurants. One toss has two results, and two tosses have four. Neither is three. What do you do?</p>
<p>A computer has the same problem all the time. Deep inside, it can only make random bits, that is, toss coins. From these it must roll dice, shuffle cards and draw lots. Many programs do it slightly wrong. The error is small, but it is there, and in a casino or in a secret code it matters.</p>
<p>So here is how to do it exactly right, and with as few tosses as possible.</p>
<p>John von Neumann solved one part of it in 1951, and Donald Knuth and Andrew Yao found the best possible method in 1976.</p>
<p>I like it because the best way to toss a coin turns out to be reading a number, digit by digit.</p>

<h3 id="three-restaurants">Three Restaurants</h3>
<p>Toss twice:</p>
<table class="steps words">
<thead><tr><th>tosses</th><th>you go to</th></tr></thead>
<tbody>
<tr><td>heads, heads</td><td>the Italian</td></tr>
<tr><td>heads, tails</td><td>the Indian</td></tr>
<tr><td>tails, heads</td><td>the Greek</td></tr>
<tr><td>tails, tails</td><td>toss again</td></tr>
</tbody>
</table>
<p>That is perfectly fair, because the first three rows are equally likely. Three times out of four you are done after two tosses. On average it takes $2.67$.</p>
<p><b>It must be possible that you never finish.</b> After any fixed number of tosses there are $2, 4, 8, 16$ results, and none of these numbers can be divided by $3$. So every method for three either starts again now and then, or it isn't fair.</p>
<p><b>The usual shortcut isn't fair.</b> Take a random number from $0$ to $7$ and keep the remainder after dividing by $3$. Then $0$ and $1$ come up three times in eight, and $2$ only twice. Programmers write this as <code>rand() % 3</code>. With large random numbers the error is tiny, but it never goes away.</p>

<h3 id="uniform-integers">Don't Throw Anything Away</h3>
<p>Now choose one of five. Three tosses give a number from $0$ to $7$. If it is $0$ to $4$, you are done. If it is $5$, $6$ or $7$, you could start again.</p>
<p>But wait. If it is $5$, $6$ or $7$, all three are equally likely. So you still hold a fair choice between three things. Keep it! One more toss turns three into six. Five of the six are an answer, and with the last one you start again.</p>
<table class="steps">
<thead><tr><th>way</th><th>tosses on average</th></tr></thead>
<tbody>
<tr><td>always start again</td><td>4.8</td></tr>
<tr><td>keep what is left</td><td class="result">3.6</td></tr>
</tbody>
</table>
<p>Jérémie Lumbroso described it in 2013. It works for every number, and the program has only six lines.</p>

<h3 id="a-fair-bit-from-a-biased-coin">And if the Coin Is Bent?</h3>
<p>Your coin shows heads nine times out of ten. Can it still be fair? Yes. Toss twice and look at the order.</p>
<p>Heads then tails has a chance of $0.9 \cdot 0.1$. Tails then heads has $0.1 \cdot 0.9$. <b>That is the same.</b> So for "heads, tails" say heads, for "tails, heads" say tails, and otherwise toss again.</p>
<p>You don't even have to know how bent the coin is. But the more it is bent, the longer it takes. Here you need $11$ tosses on average for one fair result.</p>
<p>That was von Neumann's idea. It needs tosses that don't depend on each other. A coin that remembers the last toss would spoil it.</p>

<h3 id="the-knuth-yao-tree">Unequal Chances</h3>
<p>Now four prizes, and they aren't equally likely. $a$ has $3$ chances in $8$, $b$ and $c$ have $2$ each, and $d$ has $1$. You could toss three times and look it up in a table. But often you know earlier.</p>
<p>Put the prizes on a tree, as high up as possible. Each toss goes down to the left or to the right:</p>
<img src="img/ddg.svg" alt="a tree with two branches at each point; a, b and c hang on the second level, and a second a and d on the third; next to it the chances: a 3 in 8, b 2 in 8, c 2 in 8, d 1 in 8"/>
<p>A place on the second level is reached one time in four, or two in eight. That is just right for $b$ and for $c$. A place on the third level is reached one time in eight, and that fits $d$. And $a$ has three in eight, so it gets one place on each of the two levels, $2 + 1$.</p>
<p>Three times out of four you are done after two tosses. The average is $2.25$, and not $3$.</p>
<p><b>How do you find the places?</b> Write the chance in binary. $\frac38$ is $0.011$. There is a $1$ in the second place and a $1$ in the third, and these are exactly the two levels. So the digits of the chance tell you where to hang it.</p>
<p><b>Nobody can do better.</b> Knuth and Yao proved that this tree needs the fewest tosses of all. It is never more than two tosses above the <a href="../entropy/index.html">entropy</a>, which is the least that anyone can hope for. Here that is $1.9$.</p>
<p><b>You don't need to draw the tree.</b> You only need to know how many open places there are on each level. So it also works for chances such as one in three, whose digits never end.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Most of the time a library does it for you:</p>
<ul>
<li><b>A number from $1$ to $n$.</b> Take the function of your library for it, such as <code>randrange</code> in Python. Good ones do what you saw above. Don't write <code>% n</code>.</li>
<li><b>Unequal chances, and very many draws.</b> Take the <a href="../alias-method/index.html">alias method</a>. It uses more random bits, but each draw is one look into a table.</li>
<li><b>Each random bit is expensive, or it must be exact.</b> Then take this one. New secret codes that quantum computers can't break draw their small errors in this way.</li>
</ul>
<p><b>Mind the time.</b> How long the search takes depends on what comes out. In a secret code somebody could measure that. There you must always go down to the same level.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>fair(n) {                   # 0 to n - 1
  v <- 1                    # c is fair among v values
  c <- 0
  repeat {
    v <- 2 * v
    c <- 2 * c + toss()     # toss gives 0 or 1
    if v >= n {
      if c &lt; n: return c
      v <- v - n            # keep what is left
      c <- c - n
    }
  }
}

unequal(w) {                # weights like 3, 2, 2, 1
  S <- sum of w
  d <- 0
  repeat {
    d <- 2 * d + toss()
    for each prize i {
      w[i] <- 2 * w[i]      # the next binary digit
      if w[i] >= S {
        w[i] <- w[i] - S
        if d = 0: return i
        d <- d - 1
      }
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Enter the weights of your prizes and draw a hundred thousand times. The blue bars are what came, and the red lines are what should come. You also see how many tosses it took. Below that, make fair tosses from a bent coin.</p>
'''
demo_js = ESC + r'''

function kyRun() {
    const out = document.getElementById('kyout'), w = document.getElementById('kyw').value.split(/[\s,]+/).filter(Boolean).map(Number), T = Math.floor(+document.getElementById('kyt').value);
    if (!w.length || w.some(x => !Number.isInteger(x) || x < 0) || w.every(x => x === 0) || w.length > 20) { out.textContent = 'Write up to 20 whole numbers, not all of them zero.'; return; }
    if (!(T >= 1 && T <= 1000000)) { out.textContent = 'Between 1 and 1,000,000 samples.'; return; }
    let used = 0; const bit = () => { used++; return Math.random() < 0.5 ? 1 : 0; };
    const count = new Array(w.length).fill(0), S = w.reduce((a, b) => a + b, 0);
    for (let k = 0; k < T; k++) count[knuthYao(w, bit)]++;
    const H = -w.reduce((h, x) => h + (x ? x / S * Math.log2(x / S) : 0), 0), top = Math.max(...count, ...w.map(x => x / S * T));
    let svg = '<svg viewBox="0 0 480 170" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    const bw = Math.min(40, 440 / w.length);
    w.forEach((x, i) => {
        const X = 30 + i * bw, h = 120 * count[i] / top, e = 120 * x / S * T / top;
        svg += '<rect x="' + X + '" y="' + (140 - h) + '" width="' + (bw - 6) + '" height="' + h + '" fill="blue" fill-opacity="0.3" stroke="blue"/>' +
            '<line x1="' + (X - 2) + '" y1="' + (140 - e) + '" x2="' + (X + bw - 4) + '" y2="' + (140 - e) + '" stroke="red" stroke-width="2"/>' +
            '<text x="' + (X + bw / 2 - 3) + '" y="156" text-anchor="middle" font-size="11" fill="gray">' + i + '</text>';
    });
    svg += '</svg>';
    out.innerHTML = svg + '<p>' + T.toLocaleString('en-US') + ' draws. Blue is what came, red is what should come. It took ' + (used / T).toFixed(3) + ' random bits per draw. No method can do it with fewer than ' + H.toFixed(3) + '.</p>';
}
function vnRun() {
    const out = document.getElementById('vnout'), q = +document.getElementById('vnq').value;
    if (!(q > 0 && q < 1)) { out.textContent = 'The chance must be between 0 and 1.'; return; }
    let flips = 0, ones = 0; const T = 100000, coin = () => { flips++; return Math.random() < q ? 1 : 0; };
    for (let k = 0; k < T; k++) ones += vonNeumann(coin);
    out.textContent = T.toLocaleString('en-US') + ' fair results, ' + (ones / T * 100).toFixed(2) + '% ones, ' + (flips / T).toFixed(2) + ' flips for each (expected ' + (1 / (q * (1 - q))).toFixed(2) + ').';
}
'''
demo_html = r'''
<div id="demo">
  <label>weights <input id="kyw" size="24" value="3, 2, 2, 1"/></label>
  <label>draws <input id="kyt" size="8" value="100000"/></label>
  <button onClick="kyRun()">Draw</button>
  <div id="kyout"></div>
  <label>bent coin, chance of heads <input id="vnq" size="5" value="0.1"/></label>
  <button onClick="vnRun()">Make it fair</button>
  <p id="vnout"></p>
</div>'''
further = [
 '<li>Various Techniques Used in Connection with Random Digits - von Neumann (1951), National Bureau of Standards Applied Mathematics Series 12.</li>',
 '<li>The Complexity of Nonuniform Random Number Generation - Knuth and Yao (1976), in Algorithms and Complexity: New Directions and Recent Results, Academic Press.</li>',
 '<li><a rel="external" href="https://doi.org/10.1214/aos/1176348543">Iterating von Neumann\'s Procedure for Extracting Random Bits</a> - Peres (1992).</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/1304.1916">Optimal Discrete Uniform Generation from Coin Flips, and Applications</a> - Lumbroso (2013), the Fast Dice Roller.</li>',
]
page('knuth-yao/index.html', 'Exact Sampling from Random Bits (Knuth-Yao)', body, 'cores/knuth-yao.js', demo_js, demo_html, 'kyRun(); vnRun();', further)
