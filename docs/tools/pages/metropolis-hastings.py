import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A singer travels between three islands. She wants to be fair. If an island has three times as many people, she wants to sing there three times as often.</p>
<p>But nobody has ever counted all the people. She only learns how many live where she is, and how many on the island next to it. How does she do it?</p>
<p>She needs a coin and a die, and one simple rule for the evening. After a few months it comes out right by itself.</p>
<p>That is more useful than it sounds. In science you often know that one explanation is twice as likely as another. But how likely it is in itself, nobody can work out, because there are far too many explanations. With the rule of the singer you don't have to.</p>
<p>I like it because it only ever compares two things, and in the end the whole picture is right.</p>

<h3 id="propose-and-accept">Three Islands</h3>
<p>On $A$ live one thousand people, on $B$ two and on $C$ three. Every evening the singer tosses a coin. It says which of the two other islands comes next. Then she compares:</p>
<ul>
<li>If more people live there, she goes.</li>
<li>If fewer live there, she goes only sometimes. With half as many people it is one evening in two, with a third it is one in three. The die decides that. Otherwise she stays and sings here again.</li>
</ul>
<table class="steps words">
<thead><tr><th>day</th><th>she is on</th><th>the coin says</th><th>she goes with</th><th>the die</th><th></th></tr></thead>
<tbody>
<tr><td>1</td><td class="result">A</td><td>B</td><td>any number</td><td></td><td>goes</td></tr>
<tr><td>2</td><td class="result">B</td><td>C</td><td>any number</td><td></td><td>goes</td></tr>
<tr><td>3</td><td class="result">C</td><td>A</td><td>1 or 2</td><td>5</td><td>stays</td></tr>
<tr><td>4</td><td class="result">C</td><td>B</td><td>1 to 4</td><td>2</td><td>goes</td></tr>
<tr><td>5</td><td class="result">B</td><td>A</td><td>1 to 3</td><td>4</td><td>stays</td></tr>
<tr><td>6</td><td class="result">B</td><td></td><td></td><td></td><td></td></tr>
</tbody>
</table>
<p>After six days that says little. After six thousand it is about $1{,}000$ days on $A$, $2{,}000$ on $B$ and $3{,}000$ on $C$. Nobody has told her these numbers.</p>
<p><b>Why does it come out right?</b> Imagine that many singers are on the way, and they are already spread as they should be, one on $A$, two on $B$ and three on $C$. Half of those on $A$ are sent to $B$ by the coin, and all of them go. That is half a singer. Of the two on $B$ one is sent to $A$, and she goes every other time. That is half a singer too. So as many go there as come back, and it is the same between all islands. The spread stays as it is.</p>

<h3 id="a-bent-coin">A Bent Coin</h3>
<p>What does a scientist do with this? You toss a bent coin ten times, and seven times it is heads. How bent is it?</p>
<p>Perhaps it comes up heads in $7$ of $10$ tosses. But $6$ or $8$ of $10$ would also fit. For each such guess $p$ you can calculate how well it fits, with $p^7 \cdot (1 - p)^3$. For $0.5$ that is about $0.001$, and for $0.6$ about $0.0018$. So $0.6$ fits almost twice as well.</p>
<p>These numbers aren't probabilities yet. For that you would have to divide by the sum over all guesses. With one coin that is possible. With a hundred unknown numbers at once nobody can do it.</p>
<p>So send the singer. Her islands are the guesses. She compares two of them at a time, and <b>the sum isn't needed for that</b>. Write down where she is each evening. If she was between $0.4$ and $0.9$ on $95$ of $100$ evenings, that is your answer.</p>

<h3 id="step-size-and-mixing">How Far Should She Go?</h3>
<p>If there are many places in a row, she doesn't look at the whole country. She only looks a little to the left or right of where she is. How far? Here are two mountains, and two walks that begin on the lower one:</p>
<img src="img/traces.svg" alt="left the outline of two equal mountains; in the middle a walk with small steps that never leaves the lower one; on the right a walk with large steps that jumps back and forth between both"/>
<p>With small steps she goes almost every time, but she never gets across the valley. Looking at her list, you would think that there is only one mountain. <b>And nothing warns you.</b></p>
<p>With large steps she often lands somewhere low and stays where she is. But now and then she jumps across. As a rule of thumb, the step is good if she goes on a quarter to a half of the evenings.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Sometimes there is something simpler:</p>
<ul>
<li><b>One or two unknown numbers.</b> Go through all values on a grid and add them up. Then you don't need a singer.</li>
<li><b>You can draw directly.</b> For dice or a table of chances take <a href="../alias-method/index.html">a method for that</a>. Then the draws don't depend on each other.</li>
<li><b>You only want the best place.</b> Let the singer get lazier and lazier. That is <a href="../simulated-annealing/index.html">simulated annealing</a>.</li>
<li><b>Very many unknown numbers.</b> Then she needs a sense of direction. The large programs for statistics give her one.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Count the evening when she stays.</b> It is the most common mistake to write down only the evenings on which she travels. Then $C$ comes out far too small.</p>
<p><b>Forget the beginning.</b> She started somewhere by chance. Throw away the first thousand evenings or so.</p>
<p><b>Neighbouring evenings are alike.</b> Twenty thousand evenings tell you less than twenty thousand separate draws, often ten times less. The demo says how many they are worth.</p>
<p><b>Send several singers from different places.</b> If they tell you different things, none of them is done yet.</p>
<p>Nicholas Metropolis and four colleagues published it in 1953, to calculate a liquid. W. Keith Hastings made it more general in 1970, for coins that prefer one side. In books the list of evenings is a Markov chain, and "as many go there as come back" is detailed balance.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>wander(height, start, n) {
  x <- start
  repeat n times {
    y <- somewhere near x, left or right
         with the same chance
    ratio <- height(y) / height(x)
    if a random number from 0 to 1 &lt; ratio:
      x <- y                  # always when higher
    write down x              # also when she stays
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>The black line shows the mountains, and the blue bars show how often she was where. Below in red are the last $2{,}000$ evenings. Begin with small steps, then make them larger until both mountains appear. At what size does it get worse again?</p>
'''
demo_js = ESC + r'''

const MH_TARGETS = [
    { name: 'Two mountains', logp: x => Math.log(Math.exp(-((x + 4) ** 2) / 2) + Math.exp(-((x - 4) ** 2) / 2)), lo: -9, hi: 9, x0: -4 },
    { name: 'One mountain', logp: x => -((x - 3) ** 2) / 8, lo: -5, hi: 11, x0: -4 },
    { name: 'Steep on the left', logp: x => x > 0 ? 2 * Math.log(x) - x : -Infinity, lo: 0, hi: 14, x0: 1 },
    { name: 'Very wide at the foot', logp: x => -Math.log(1 + x * x), lo: -12, hi: 12, x0: 0 },
];
function mhRun() {
    const T = MH_TARGETS[+document.getElementById('mht').value], step = +document.getElementById('mhs').value, n = +document.getElementById('mhn').value;
    document.getElementById('mhsv').textContent = step;
    const { chain, acceptance } = metropolis(T.logp, T.x0, n + 1000, step);
    const kept = chain.slice(1000), W = 480, L = 20, R = 460, H = 150;
    const bins = 60, cnt = new Array(bins).fill(0), X = v => L + (v - T.lo) / (T.hi - T.lo) * (R - L);
    kept.forEach(v => { const b = Math.floor((v - T.lo) / (T.hi - T.lo) * bins); if (b >= 0 && b < bins) cnt[b]++; });
    // the target, normalised numerically over the plotted range for comparison
    const xs = Array.from({ length: 241 }, (_, k) => T.lo + (T.hi - T.lo) * k / 240), ps = xs.map(x => Math.exp(T.logp(x)));
    const Z = ps.reduce((a, b) => a + b, 0) * (T.hi - T.lo) / 240, bw = (T.hi - T.lo) / bins;
    const dens = cnt.map(c => c / (kept.length * bw)), top = Math.max(...dens, ...ps.map(p => p / Z)) * 1.1, Y = d => H - d / top * (H - 10);
    let svg = '<svg viewBox="0 0 ' + W + ' 306" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="how often she was where, and her way">';
    dens.forEach((d, b) => svg += '<rect x="' + (L + b * (R - L) / bins).toFixed(1) + '" y="' + Y(d).toFixed(1) + '" width="' + ((R - L) / bins - 0.5).toFixed(1) + '" height="' + (H - Y(d)).toFixed(1) + '" fill="#dde6ff" stroke="blue" stroke-width="0.5"/>');
    svg += '<path d="M' + xs.map((x, k) => X(x).toFixed(1) + ',' + Y(ps[k] / Z).toFixed(1)).join(' L') + '" fill="none" stroke="black" stroke-width="1.5"/>';
    svg += '<line x1="' + L + '" y1="' + H + '" x2="' + R + '" y2="' + H + '" stroke="#999999"/>';
    [T.lo, (T.lo + T.hi) / 2, T.hi].forEach(v => svg += '<text x="' + X(v) + '" y="' + (H + 14) + '" text-anchor="middle" font-size="10" fill="gray">' + v + '</text>');
    const last = kept.slice(-2000), t0 = 192, t1 = 300, TY = v => t1 - (Math.min(Math.max(v, T.lo), T.hi) - T.lo) / (T.hi - T.lo) * (t1 - t0);
    svg += '<path d="M' + Array.from(last, (v, k) => (L + k * (R - L) / last.length).toFixed(1) + ',' + TY(v).toFixed(1)).join(' L') + '" fill="none" stroke="red" stroke-width="0.6"/>';
    svg += '<g transform="translate(' + L + ',' + (t0 - 6) + ')">' + /*text 10 gray start the last 2000 states, time running right*/'' + '</g>';
    document.getElementById('mhfig').innerHTML = svg + '</svg>';
    let m = 0; for (const v of kept) m += v; m /= kept.length;
    document.getElementById('mhnote').textContent = T.name + ', steps of about ' + step + '. She went on ' + (100 * acceptance).toFixed(0) + ' of 100 evenings, and on average she was at ' + m.toFixed(2) + '. The ' + kept.length + ' evenings are worth about ' + Math.round(effectiveSize(kept)) + ' separate draws.';
}
'''
demo_html = r'''
<div id="demo">
  <label>country <select id="mht" onchange="mhRun()"><option value="0" selected>two mountains</option><option value="1">one mountain</option><option value="2">steep on the left</option><option value="3">very wide at the foot</option></select></label>
  <label>step <input type="range" id="mhs" min="0.1" max="10" step="0.1" value="1" style="width: 30%;" oninput="mhRun()" /> <span id="mhsv">1</span></label>
  <label>evenings <select id="mhn" onchange="mhRun()"><option>5000</option><option selected>20000</option><option>100000</option></select></label>
  <button onClick="mhRun()">Run again</button>
  <div id="mhfig"></div>
  <p id="mhnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1063/1.1699114">Equation of State Calculations by Fast Computing Machines</a> - Metropolis, Rosenbluth, Rosenbluth, Teller and Teller (1953).</li>',
 '<li><a rel="external" href="https://doi.org/10.1093/biomet/57.1.97">Monte Carlo Sampling Methods Using Markov Chains and Their Applications</a> - Hastings (1970), proposals that are not symmetric.</li>',
 '<li><a rel="external" href="https://doi.org/10.1214/aoap/1034625254">Weak Convergence and Optimal Scaling of Random Walk Metropolis Algorithms</a> - Roberts, Gelman and Gilks (1997), the 0.234 acceptance rate.</li>',
 '<li><a href="../ziggurat/index.html">Ziggurat Algorithm</a> - exact, independent draws when the density is simple enough.</li>',
]
page('metropolis-hastings/index.html', 'Metropolis-Hastings', body, 'cores/metropolis-hastings.js', demo_js, demo_html, 'mhRun();', further)
