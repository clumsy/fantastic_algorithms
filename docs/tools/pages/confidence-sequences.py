import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Is this coin fair? You toss it, and after every ten tosses you look at the result. As soon as it looks suspicious, you stop and say that the coin is bent.</p>
<p>That sounds sensible, but it goes wrong. Take a coin that is perfectly fair, and toss it up to $600$ times. In this way you will accuse it about one time in three.</p>
<p>Companies make this mistake every day. They show a new web page to half of their visitors, look at the numbers each morning, and stop when the new page seems better. Very often it isn't.</p>
<p>It isn't wrong to look. What is wrong is a rule that was made for looking only once. There are rules that let you look as often as you like and stop whenever you like. The simplest one comes from gambling.</p>
<p>I like it because it rests on something that everybody knows. In a fair game nobody gets rich.</p>

<h3 id="betting-against-the-coin">Bet Against the Coin</h3>
<p>You think that the coin shows heads too often. Then bet on heads! Begin with $1$ euro. Before each toss put half of what you have on heads. If it comes, you win as much as you put down. If not, you lose it.</p>
<p>So with heads you have $1.5$ times as much, and with tails half as much. The coin shows this:</p>
<table class="steps">
<thead><tr><th>toss</th><th>you have</th></tr></thead>
<tbody>
<tr><td>heads</td><td>1.50</td></tr>
<tr><td>heads</td><td>2.25</td></tr>
<tr><td>heads</td><td>3.38</td></tr>
<tr><td>tails</td><td>1.69</td></tr>
<tr><td>heads, four times</td><td>8.54</td></tr>
<tr><td>heads</td><td>12.81</td></tr>
<tr><td>heads</td><td>19.22</td></tr>
<tr><td>heads</td><td class="result">28.83</td></tr>
</tbody>
</table>
<p>After $11$ tosses you have more than $20$ euros. If the coin were fair, this would be a fair game, and that hardly ever happens in a fair game. So you say that the coin is bent.</p>
<p><b>The rule is this.</b> Stop as soon as you have $20$ times what you began with. If the coin is fair, you will be wrong at most one time in $20$, however long you play and however often you look.</p>

<h3 id="why-it-is-safe">Why at Most One in Twenty</h3>
<p>Let $1{,}000$ people play against a fair coin, each with one euro. Everybody who gets to $20$ euros stops.</p>
<p>In a fair game nobody wins on average. So all of them together still have about $1{,}000$ euros. Now, how many of them can have $20$? At most $50$, because they would already own all the money there is. And $50$ of $1{,}000$ is one in twenty.</p>
<p><b>It doesn't matter when you look.</b> The sum of the money stays the same after ten tosses and after ten thousand. This is why you may stop whenever you like, or go on for longer than you had planned.</p>
<p>Jean Ville proved this in 1939.</p>

<h3 id="betting-against-each-mean">From a Bet to a Range</h3>
<p>Often you don't only ask whether the coin is fair. You want to know how often it shows heads.</p>
<p>So let many gamblers play. One bets against $50\%$, one against $51\%$, one against $52\%$, and so on. For each of them the game is made so that it would be fair if his number were the true one.</p>
<p><b>Whoever gets rich has shown that his number is wrong.</b> Those who are still poor stand for the numbers that are still possible. Together they make a range, and it gets narrower with every toss.</p>
<p>The gambler with the true number plays a fair game. So he gets rich at most one time in $20$. With $95\%$ certainty the true number is in the range, all the time, from the first toss to the last.</p>

<h3 id="peeking-breaks-fixed-intervals">The Usual Range and This One</h3>
<p>Here are $2{,}000$ tosses of a fair coin. The red lines are the range from the textbook, worked out again after each toss. The blue band is the range of the gamblers:</p>
<img src="img/stream.svg" alt="a light blue band that gets narrower from 10 to 2,000 tosses and always contains the black line at 0.5; two red lines, closer together, that lie above 0.5 after about 600 tosses"/>
<p>After $634$ tosses the red range no longer contains $0.5$. If you look at that moment, you accuse a fair coin. The blue band never leaves it out.</p>
<p>We did that with $150$ fair coins, $600$ tosses each, and looked after every ten:</p>
<table class="steps">
<thead><tr><th>rule</th><th>coins accused</th></tr></thead>
<tbody>
<tr><td>the textbook, looking once at the end</td><td>about 8</td></tr>
<tr><td>the textbook, looking 60 times</td><td class="result">54</td></tr>
<tr><td>the gamblers, looking 60 times</td><td class="result">0</td></tr>
</tbody>
</table>
<p><b>This has a price.</b> At the end the blue band was about twice as wide as the red one. To make it as narrow, you need about four times as many tosses.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Decide before you begin:</p>
<ul>
<li><b>You know the number of tosses beforehand, and you look only once.</b> Take the usual range. It is narrower.</li>
<li><b>You will look three or four times, at moments that are fixed.</b> Tests of new medicines do it like that. There are rules for it that cost only a little.</li>
<li><b>You want to look all the time</b>, stop early if it is clear, or go on if it isn't. Then take the gamblers.</li>
</ul>
<p><b>Place the bet before you see the toss.</b> The gambler may use everything he saw before, and he should. But if he peeks at the next one, he gets rich in a fair game too, and nothing is proved.</p>
<p><b>The values must have limits.</b> Here they are $0$ and $1$. For the time that people spend on a page you have to set a largest value first.</p>
<p>In books this is called a confidence sequence. Herbert Robbins and Donald Darling began with it in the 1960s, and the gamblers became popular about 2020, through Ian Waudby-Smith and Aaditya Ramdas. After $t$ values the gambler against $m$ has $K_t(m) = \prod_i (1 + \lambda_i (x_i - m))$, where $\lambda_i$ is how much he dares to bet.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># the values x are between 0 and 1
watch(values) {
  for each m in 0, 0.005, ..., 1 {
    up[m]   <- 1           # bets that x is above m
    down[m] <- 1           # bets that x is below m
  }
  for each new x {
    b <- how much to bet, from the values before x
    for each m {
      up[m]   <- up[m]   * (1 + b * (x - m))
      down[m] <- down[m] * (1 - b * (x - m))
    }
    show all m where (up[m] + down[m]) / 2 &lt; 20
  }
}
# b is never so large that anyone can go broke
</code></pre>

<h3 id="demo">Demo</h3>
<p>Toss a coin $1{,}000$ times and watch both ranges. "Repeat" takes $100$ new coins, looks at each after every ten tosses, and counts how often each range was wrong at some moment.</p>
'''
demo_js = ESC + r'''

function csRun() {
    const p = Number(document.getElementById('csp').value), T = 1000, cs = new BettingCS(0.05, 201), rows = [];
    let sum = 0, sq = 0, miss = -1;
    for (let t = 1; t <= T; t++) {
        const x = Math.random() < p ? 1 : 0; cs.push(x); sum += x; sq += x;
        if (t >= 10) { const [a, b] = cs.interval(), [c, d] = cltInterval(sum, sq, t); rows.push([t, a, b, c, d]); if (t >= 30 && miss < 0 && (p < c || p > d)) miss = t; }
    }
    const X = t => 20 + Math.log10(t / 10) / 2 * 340, Y = v => 100 - (v - p) * 400;
    let svg = '<svg viewBox="0 0 380 220" width="100%" style="max-width: 560px;" xmlns="http://www.w3.org/2000/svg"><defs><clipPath id="csclip"><rect x="0" y="0" width="380" height="200"/></clipPath></defs><g clip-path="url(#csclip)">';
    svg += '<polygon points="' + rows.map(r => X(r[0]).toFixed(1) + ',' + Y(r[2]).toFixed(1)).concat(rows.slice().reverse().map(r => X(r[0]).toFixed(1) + ',' + Y(r[1]).toFixed(1))).join(' ') + '" fill="#dde6ff"/>';
    for (const k of [3, 4]) svg += '<path d="M' + rows.filter(r => r[0] >= 30).map(r => X(r[0]).toFixed(1) + ',' + Y(r[k]).toFixed(1)).join(' L') + '" fill="none" stroke="red" stroke-width="1.2"/>';
    svg += '<line x1="20" y1="' + Y(p) + '" x2="360" y2="' + Y(p) + '" stroke="black" stroke-width="1.5"/></g>';
    for (const dv of [-0.2, 0.2]) if (p + dv > 0 && p + dv < 1) svg += '<line x1="20" y1="' + Y(p + dv) + '" x2="360" y2="' + Y(p + dv) + '" stroke="gray" stroke-dasharray="3,3"/><text x="364" y="' + (Y(p + dv) + 4) + '" font-size="11">' + (p + dv).toFixed(1) + '</text>';
    svg += '<text x="364" y="' + (Y(p) + 4) + '" font-size="11">' + p + '</text><g transform="translate(20,215)">' + /*text 11 black start 10*/'' + '</g><g transform="translate(190,215)">' + /*text 11 black middle blue: sequence, red: fixed interval*/'' + '</g><g transform="translate(360,215)">' + /*text 11 black end 1000 flips*/'' + '</g>';
    document.getElementById('csfig').innerHTML = svg + '</svg>';
    const last = rows[rows.length - 1];
    document.getElementById('csout').textContent = 'After 1,000 tosses the gamblers say ' + last[1].toFixed(3) + ' to ' + last[2].toFixed(3) + ', and the textbook says ' + last[3].toFixed(3) + ' to ' + last[4].toFixed(3) + '. ' + (miss > 0 ? 'The textbook range was wrong for the first time after ' + miss + ' tosses. The truth is ' + p + '.' : 'This time the textbook range was never wrong.');
}
function csRepeat() {
    const p = Number(document.getElementById('csp').value); let a = 0, b = 0;
    for (let s = 0; s < 100; s++) {
        const cs = new BettingCS(0.05, 101); let sum = 0, sq = 0, m1 = false, m2 = false;
        for (let t = 1; t <= 500; t++) { const x = Math.random() < p ? 1 : 0; cs.push(x); sum += x; sq += x; if (t % 10 === 0) { const [u, v] = cs.interval(); if (p < u || p > v) m1 = true; if (t >= 30) { const [c, d] = cltInterval(sum, sq, t); if (p < c || p > d) m2 = true; } } }
        if (m1) a++; if (m2) b++;
    }
    document.getElementById('csout').textContent = '100 coins, 500 tosses each, and a look after every 10: the gamblers were wrong with ' + a + ' of them, the textbook range with ' + b + '.';
}
'''
demo_html = r'''
<div id="demo">
  <p><label>heads <select id="csp" onchange="csRun()"><option>0.1</option><option>0.3</option><option selected>0.5</option></select></label>
  <button onClick="csRun()">New coin</button> <button onClick="csRepeat()">Repeat 100 times</button></p>
  <div id="csfig"></div>
  <p id="csout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1093/jrsssb/qkad009">Estimating Means of Bounded Random Variables by Betting</a> - Waudby-Smith and Ramdas (2023), Journal of the Royal Statistical Society B: the betting construction.</li>',
 '<li><a rel="external" href="https://doi.org/10.1214/20-AOS1991">Time-uniform, Nonparametric, Nonasymptotic Confidence Sequences</a> - Howard, Ramdas, McAuliffe and Sekhon (2021), Annals of Statistics.</li>',
 '<li><a rel="external" href="https://doi.org/10.1287/opre.2021.2135">Always Valid Inference: Continuous Monitoring of A/B Tests</a> - Johari, Koomen, Pekelis and Walsh (2022), Operations Research.</li>',
]
page('confidence-sequences/index.html', 'Confidence Sequences: Intervals You Can Watch', body, 'cores/confidence-sequences.js', demo_js, demo_html, 'csRun();', further)
