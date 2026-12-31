import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Hundreds of thousands of people want to go climbing in pairs, but only with somebody they know. How do you find as many pairs as possible?</p>
<p>With <a href="../blossom/index.html">rings that become one person</a> there is a way to do it. But you search anew for each person who is left over, one after the other. With so many people that takes a long time.</p>
<p>It would be better to help many at once. For helpers and jobs, where there are two sides, that has been known for a long time. It is called <a href="../hopcroft-karp/index.html">Hopcroft-Karp</a>, and it works in rounds. In every round as many people as possible change partners at the same time.</p>
<p>Among climbers there are no two sides, and rings get in the way. It took years until somebody found out how to do it all the same. This post tells you the idea. It is one of the most difficult ones on this site, but the heart of it is a simple picture. Two people walk down a mountain and try not to meet.</p>
<p>I like it because in the end only one question is left. Do they get down separately, or is there a place that both have to pass?</p>

<h3 id="levels-and-bridges">How Far Away Is Everybody?</h3>
<p>These are the eight climbers from the other post. Three pairs have formed, Bob and Cleo, Dan and Eve, Finn and Gus. Ann and Hal are left over. Ann knows Bob, Hal knows Dan, Cleo also knows Dan and Gus, and Eve knows Finn.</p>
<p>Begin with those who are left over, and go outwards step by step. First to somebody they know, then to that one's partner, then again to somebody they know:</p>
<table class="steps words">
<thead><tr><th>step</th><th>who</th><th>because</th></tr></thead>
<tbody>
<tr><td>0</td><td>Ann, Hal</td><td>they have nobody</td></tr>
<tr><td>1</td><td>Bob, Dan</td><td>Ann knows Bob, Hal knows Dan</td></tr>
<tr><td>2</td><td>Cleo, Eve</td><td>they are the partners</td></tr>
<tr><td>3</td><td>Gus, Finn</td><td>Cleo knows Gus, Eve knows Finn</td></tr>
<tr><td></td><td class="result">Gus and Finn</td><td>are partners, so the two ways meet here</td></tr>
</tbody>
</table>
<p>Draw it like a mountain. Those who are left over are at the bottom, and with every step you go up. At the top is the pair of Gus and Finn. Such a place, where two ways meet, we call a <b>bridge</b>.</p>

<h3 id="double-depth-first-search">Two Walkers</h3>
<p>Now put a walker on each side of the bridge, one with Gus and one with Finn. Both want to get down, each to a person who is left over, but to two <em>different</em> ones. And they may never step on the same place.</p>
<img src="img/two-ways.svg" alt="two mountains; on the left the walkers start at Gus and Finn and come down on two sides to Ann and Hal; on the right Hal is missing, the walkers start at Eve and Finn, and both have to pass Cleo"/>
<p>In the left picture they can. One goes over Cleo and Bob to Ann, the other over Eve and Dan to Hal. Put the two ways together, and you have what you need. All along the way people change partners. Ann takes Bob, Cleo takes Gus, Finn takes Eve, and Dan takes Hal. Now there are four pairs.</p>
<p>In the right picture Hal has stayed at home. This time the bridge is higher up, between Eve and Finn. The walkers set off, and <b>both of them get to Cleo</b>. There is no way round. One of them goes back and looks for another path, then the other one, but there isn't any.</p>
<p>So here nothing can be done. But the walkers have found something else. Cleo, Dan, Eve, Finn and Gus form a ring, and everybody who comes to it has to pass Cleo. From now on, whoever steps on one of the others jumps straight to Cleo. So the ring becomes one person here too, without anything having to be redrawn.</p>

<h3 id="phases">Many at Once</h3>
<p>Below all of this lie the rounds. A round goes like this:</p>
<ul>
<li>Climb the mountain step by step, from everybody who is left over at once.</li>
<li>As soon as there is a bridge, send two walkers down.</li>
<li>If they get down separately, these people change partners. They are done for this round, and nobody else may step on them.</li>
<li>On the step where this has worked for the first time, go through all the other bridges too. Then the round is over.</li>
</ul>
<p>So in each round only the shortest ways are taken, but as many as there is room for. After that the shortest way that is left is longer than before. The longer the ways, the fewer of them can lie side by side. That is why few rounds are enough. With $100{,}000$ people who know three others on average, the program below needed $43$ rounds and two seconds.</p>
<p>And no walker ever has to go up again for long. Whoever has been somewhere in vain leaves a mark there, and nobody tries it again. So a whole round looks at each acquaintance only a few times.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how many people there are, and whether there are two sides:</p>
<ul>
<li><b>Two sides, such as helpers and jobs.</b> Take <a href="../hopcroft-karp/index.html">Hopcroft-Karp</a>. It is just as quick and much shorter.</li>
<li><b>Up to some ten thousand people.</b> Take the <a href="../blossom/index.html">rings</a>. They are slower, but easier to get right.</li>
<li><b>Really many people without two sides.</b> Take this, or better a finished library.</li>
<li><b>Some pairs are better than others.</b> For that there is <a href="../weighted-matching/index.html">another method</a>.</li>
<li><b>It needn't be the very best.</b> If you simply pair up whoever is free, you get at least half as many pairs as possible, usually more than ninety percent.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>The two must take turns.</b> Always the one who is higher up moves. If one of them simply runs ahead, it may take the only way down from the other.</p>
<p><b>The bridges have to be done in the right order,</b> the lowest first. Otherwise a ring is closed too early.</p>
<p><b>When a way leads through a ring, open the ring afterwards.</b> The walker has jumped, but the people in between have to change partners too.</p>
<p><b>Test it against something simple.</b> Take small groups and try all possibilities. Most mistakes only show with rings inside rings.</p>
<p>Silvio Micali and Vijay Vazirani published it in 1980, when both were still students. A complete proof that it is right came only more than thirty years later, from Vazirani.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>round() {
  everybody who is left over stands on step 0
  for step = 0, 1, 2, ... {
    from everybody on this step go on
      (even: to those they know, odd: to the partner)
      somebody new: stands on the next step
      somebody seen before: remember a bridge
    for each bridge whose turn it is {
      send two walkers down, the higher one moves
      both down, at different people:
        everybody on the way changes partners
      both stuck at the same person:
        the others jump to this one from now on
    }
    if anybody has changed partners: the round is over
  }
}

repeat round() until nobody changes any more
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the eight climbers, and at first nobody has a partner. Go through the rounds. Pairs that are new are orange, those that stay are blue, and dashed ones have split up. Then take out <code>Dan Hal</code>. Why is one pair fewer the best you can do now?</p>
'''
demo_js = ESC + GRAPH_JS + r'''

let mvState = null;
function mvRandom() {
    const n = 16, out = new Set();
    while (out.size < 22) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) out.add(Math.min(u, v) + ' ' + Math.max(u, v)); }
    document.getElementById('mvedges').value = [...out].join(', ');
    mvRun();
}
function mvRun() {
    const { names, E } = gdParse(document.getElementById('mvedges').value, false), trace = [];
    mvMatching(names.length, E, trace);
    const steps = [], mate = new Array(names.length).fill(-1);
    trace.forEach(({ paths, petals }) => {
        if (!paths.length) return;
        const before = mate.slice();
        paths.forEach(P => { for (let k = 0; k + 1 < P.length; k += 2) { mate[P[k]] = P[k + 1]; mate[P[k + 1]] = P[k]; } });
        steps.push({ paths, petals, before, after: mate.slice() });
    });
    mvState = { names, E, steps, k: 0 };
    const sel = document.getElementById('mvphase');
    sel.innerHTML = steps.map((_, k) => '<option value="' + k + '">round ' + (k + 1) + '</option>').join('') || '<option>nobody</option>';
    mvShow(0);
}
function mvShow(k) {
    const { names, E, steps } = mvState, out = document.getElementById('mvout');
    if (!steps.length) { out.innerHTML = gdDraw(names, E, {}) + '<p>Nobody knows anybody, so there are no pairs.</p>'; return; }
    mvState.k = k = Math.max(0, Math.min(steps.length - 1, k));
    document.getElementById('mvphase').value = k;
    const S = steps[k], on = new Set();
    S.paths.forEach(P => { for (let j = 0; j + 1 < P.length; j++) on.add(Math.min(P[j], P[j + 1]) + '-' + Math.max(P[j], P[j + 1])); });
    const col = i => { const [u, v] = E[i], key = Math.min(u, v) + '-' + Math.max(u, v);
        if (S.after[u] === v) return on.has(key) ? 'darkorange' : 'blue';
        return 'gray'; };
    const left = i => { const [u, v] = E[i]; return S.before[u] === v && S.after[u] !== v; };
    const size = S.after.filter((v, u) => v > u).length, len = S.paths[0].length - 1;
    out.innerHTML = gdDraw(names, E, { edgeColor: col, edgeDash: left, nodeStroke: v => S.before[v] < 0 && S.after[v] >= 0 ? 'darkorange' : 'black' }) +
        '<p>Round ' + (k + 1) + ' of ' + steps.length + '. ' + (S.paths.length === 1 ? 'One way was found, ' : S.paths.length + ' ways were found, ') + (len === 1 ? 'just from one to the next' : 'with ' + len + ' steps') + ': ' +
        S.paths.map(P => P.map(v => escapeHtml(names[v])).join('–')).join('; ') + '. ' + (S.petals ? S.petals + (S.petals === 1 ? ' ring' : ' rings') + ' turned up. ' : '') + 'Now there ' + (size === 1 ? 'is 1 pair. ' : 'are ' + size + ' pairs. ') + (k === steps.length - 1 ? 'In the next round nobody can change any more, so it can’t be done better.' : '') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="mvedges" rows="3" cols="50" style="max-width: 100%;" aria-label="who knows whom">Bob Cleo, Dan Eve, Finn Gus, Ann Bob, Cleo Dan, Cleo Gus, Eve Finn, Dan Hal</textarea><br/>
  <button onClick="mvRun()">Find pairs</button>
  <button onClick="mvRandom()">Other people</button>
  <button onClick="mvShow(mvState.k - 1)">&larr; round</button>
  <select id="mvphase" onchange="mvShow(+this.value)"></select>
  <button onClick="mvShow(mvState.k + 1)">round &rarr;</button>
  <div id="mvout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1980.12">An $O(\\sqrt{|V|} \\cdot |E|)$ Algorithm for Finding Maximum Matching in General Graphs</a> - Micali and Vazirani (1980).</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/1210.4594">A Simplification of the MV Matching Algorithm and its Proof</a> - Vazirani (2012, revised 2013), the description and proof followed here.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/0202019">An $n^{5/2}$ Algorithm for Maximum Matchings in Bipartite Graphs</a> - Hopcroft and Karp (1973), the phase argument.</li>',
]
page('micali-vazirani/index.html', 'Micali-Vazirani Matching', body, 'cores/micali-vazirani.js', demo_js, demo_html, 'mvRun();', further)
