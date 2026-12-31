import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>How long do you have to shuffle a pack of cards until it is really mixed? If you stop too early, some of the old order is left. And the nasty thing is that you don't see it.</p>
<p>It is the same with computers that draw something at random by taking many small random steps. Physicists do that with magnets, and others with maps or patterns. After how many steps may they stop? Usually they guess, and take a few more to be on the safe side.</p>
<p>There is a way that tells you itself when you are done. And then the result is not nearly right but exactly right.</p>
<p>It sounds like a riddle. You don't start now and wait. You act as if you had started long, long ago, and only look at where you have got to by today.</p>
<p>I like it because the best way to forget the beginning is to put it infinitely far back.</p>

<h3 id="coalescence">A Frog on Two Stones</h3>
<p>A frog lives on two stones, a cold one and a warm one. If he sits on the cold one, he always jumps to the warm one in the next minute. If he sits on the warm one, he throws a coin. Heads, he stays. Tails, he jumps to the cold one.</p>
<p>He has been doing that for ever. On which stone is he now? If you work it out, he is on the cold one in one of three cases and on the warm one in two of three. We want to draw that with coins alone.</p>
<p>First try. Put a frog on each stone, and let both see the same coins. If it is heads, both are on the warm stone afterwards. From then on they do everything together, and it no longer matters where they began. So stop there and say "warm".</p>
<p>But that is wrong. <b>They can only ever meet on the warm stone.</b> So "cold" would never come out. The moment when you stop has spoilt it.</p>

<h3 id="from-the-past">Look at It from Today</h3>
<p>Do it the other way round. The end is fixed, and that is now. The coins of the last few minutes have fallen already. Read them backwards from now until heads comes. In that minute all frogs were on the warm stone, wherever they had come from. After that there were only tails, and he jumped to and fro:</p>
<table class="steps words">
<thead><tr><th>last coins, the newest on the right</th><th>chance</th><th>he sits now</th></tr></thead>
<tbody>
<tr><td>heads</td><td>1/2</td><td>warm</td></tr>
<tr><td>heads, tails</td><td>1/4</td><td>cold</td></tr>
<tr><td>heads, tails, tails</td><td>1/8</td><td>warm</td></tr>
<tr><td>heads, tails, tails, tails</td><td>1/16</td><td>cold</td></tr>
</tbody>
</table>
<p>Add up the cases with "warm". $\frac12 + \frac18 + \frac1{32}$ and so on makes exactly $\frac23$. Now it is right.</p>
<p>So the rule is this. Go a few minutes back and put a frog in every place. Let them all jump with the same coins until now. If they are all in the same place now, that is the answer. If not, go twice as far back and try again. <b>But keep the coins that have fallen already,</b> and throw only the older ones anew.</p>

<h3 id="ladder">Two Frogs Are Enough</h3>
<p>With a pack of cards or a magnet there are far too many places to put a frog in each. Often you don't have to.</p>
<p>Think of a ladder with seven rungs. Each minute the coin says whether all go one up or one down. The frog at the top can never be overtaken by one below him. So all the others are always between the top one and the bottom one. If those two meet, everybody has met:</p>
<img src="img/doubling.svg" alt="four attempts on a ladder with seven rungs; the frogs that start at the top and at the bottom 2, 4 or 8 minutes ago haven't met by now; those that start 16 minutes ago have met, on the second rung from the top"/>
<p>In the first three attempts they haven't met by now. Whoever started sixteen minutes ago has. Look at the right-hand part of the picture. The coins there are the same each time.</p>

<h3 id="the-ising-model">Many Little Magnets</h3>
<p>In a piece of iron sit very many little magnets, and each points up or down. Everyone would like to be like its neighbours. If it is hot, they don't care much. If it is cold, large patches come about in which all point the same way.</p>
<p>To draw such a pattern, pick a magnet again and again. Look at its neighbours and throw a coin that prefers the majority. At the top is the pattern with all magnets up, at the bottom the one with all down. The more neighbours point up, the likelier is up. So here too nobody overtakes anybody, and two patterns are enough.</p>
<p>In the demo there are $48$ times $48$ magnets. When it is warm, they meet after a few dozen rounds. Near a certain temperature it suddenly takes thousands. That is exactly where iron begins to be magnetic.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how sure you have to be:</p>
<ul>
<li><b>The sample must be exactly right, and there is an order from top to bottom.</b> Take this.</li>
<li><b>There is no such order, or nearly right will do.</b> Then <a href="../metropolis-hastings/index.html">take many steps</a> and check whether several runs agree.</li>
<li><b>A shuffled pack of cards.</b> For that there is a direct way that is exact at once. See <a href="../sattolo/index.html">shuffling</a>.</li>
<li><b>A random maze.</b> There, too, is an exact way. See <a href="../wilson/index.html">walking about and forgetting</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Never throw the old coins again.</b> If you go further back and draw everything anew, you keep trying until it suits you. Then the result is wrong again.</p>
<p><b>Don't break off when you lose patience.</b> If you throw away the attempts that take long, you prefer the ones that are quickly done. Set a limit only if you say so.</p>
<p><b>Go back twice as far each time.</b> If you always go only one minute further, you repeat the same steps far too often.</p>
<p><b>You needn't store the coins.</b> Work each one out from its minute with a hash. Then it is the same every time you ask.</p>
<p>James Propp and David Wilson published it in 1996. The magnets are the Ising model, and the steps that forget their beginning are a Markov chain.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>exact_sample(jump, top, bottom) {
  back <- 1
  repeat {
    high <- top; low <- bottom
    for each minute from back minutes ago until now {
      c <- the coin of this minute  # once and for all
      high <- jump(high, c)
      low <- jump(low, c)
    }
    if high = low: return high
    back <- 2 * back
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each point is a little magnet, blue for up and light for down. With the slider you say how much each wants to be like its neighbours. Go slowly to the right. The patches get larger, and it takes longer and longer until the two patterns meet.</p>
'''
demo_js = ESC + r'''

let cfSeed = 1;
function cfRun(newSeed) {
    if (newSeed) cfSeed = 1 + Math.floor(Math.random() * 1e9);
    const beta = +document.getElementById('cfb').value, L = 48, out = document.getElementById('cfnote');
    document.getElementById('cfbv').textContent = beta.toFixed(3);
    const t0 = performance.now(), r = isingCFTP(L, beta, cfSeed, 4096), ms = performance.now() - t0;
    const cv = document.getElementById('cfcv'), ctx = cv.getContext('2d'), img = ctx.createImageData(L, L);
    const plus = [37, 99, 235], minus = [235, 235, 235];
    for (let i = 0; i < L * L; i++) {
        const c = !r ? [150, 150, 150] : r.spins[i] > 0 ? plus : minus;
        img.data.set([c[0], c[1], c[2], 255], 4 * i);
    }
    ctx.putImageData(img, 0, 0);
    if (!r) { out.textContent = 'At ' + beta.toFixed(3) + ' the two patterns haven’t met after 4,096 rounds. ' + (beta > 0.4407 ? 'Beyond 0.4407 one stays up and the other down almost for ever.' : 'Near 0.4407 it takes very long.') + ' Move the slider to the left.'; return; }
    const M = r.spins.reduce((a, b) => a + b, 0) / (L * L);
    out.textContent = 'Both patterns started ' + r.sweeps.toLocaleString('en-US') + ' round' + (r.sweeps === 1 ? '' : 's') + ' ago and have met by now, so this one is exactly right. ' + (50 + 50 * M).toFixed(0) + ' percent of the magnets point up. That took ' + ms.toFixed(0) + ' thousandths of a second.';
}
'''
demo_html = r'''
<div id="demo">
  <label>like the neighbours <input type="range" id="cfb" min="0.05" max="0.48" step="0.005" value="0.38" oninput="document.getElementById('cfbv').textContent = (+this.value).toFixed(3)" onchange="cfRun(false)"/> <span id="cfbv">0.380</span></label>
  <button onClick="cfRun(true)">New pattern</button>
  <div><canvas id="cfcv" width="48" height="48" style="width: 288px; height: 288px; image-rendering: pixelated; border: 1px solid gray;"></canvas></div>
  <p id="cfnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1002/(SICI)1098-2418(199608/09)9:1/2%3C223::AID-RSA14%3E3.0.CO;2-O">Exact Sampling with Coupled Markov Chains and Applications to Statistical Mechanics</a> - Propp and Wilson (1996).</li>',
 '<li>Finite Markov Chains and Algorithmic Applications - Häggström (2002), with chapters on the Propp-Wilson algorithm.</li>',
]
page('coupling-from-the-past/index.html', 'Coupling from the Past', body, 'cores/coupling-from-the-past.js', demo_js, demo_html, 'cfRun(false);', further)
