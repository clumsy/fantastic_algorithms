import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are planning a tournament. You have a list of who is to play against whom. In one round many matches can go on at the same time, but no team can play twice in it. How many rounds do you need?</p>
<p>At least as many as the busiest team has matches. If somebody has six, it can't be done in five rounds. But is six always enough? Or does it get much worse if the list is a real tangle?</p>
<p>It never does. One more round is always enough, however tangled the list may be. That isn't obvious at all, and it took until 1964 before somebody proved it.</p>
<p>The same question comes up when computers send data to each other and each can only talk to one at a time. And with lessons too, because a teacher can't be in two classes at once.</p>
<p>I like it because the proof is a set of instructions. If a match doesn't fit in, you move a few others, and then it does.</p>

<h3 id="four-matches">Four Matches</h3>
<p>Ann plays against Bob, Bob against Cleo, Cleo against Dan and Dan against Eva. Nobody has more than two matches, so two rounds should be enough. Enter one match after the other, each in the first round in which both are free:</p>
<table class="steps words">
<thead><tr><th>match</th><th>at first</th><th>after moving</th></tr></thead>
<tbody>
<tr><td>Ann and Bob</td><td>round 1</td><td>round 1</td></tr>
<tr><td>Bob and Cleo</td><td>round 2</td><td>round 2</td></tr>
<tr><td>Dan and Eva</td><td>round 1</td><td class="result">round 2</td></tr>
<tr><td>Cleo and Dan</td><td>?</td><td class="result">round 1</td></tr>
</tbody>
</table>
<p>The last match gets stuck. Cleo is free in round $1$ and Dan in round $2$, but there is no round in which both are free. Do you need a third one?</p>
<p>No. Move Dan and Eva to round $2$. That is fine with Eva, because she has nothing else on. Now Dan is free in round $1$ as well, and the match fits in.</p>
<p><b>And if Eva had already had a match in round $2$?</b> Then that one goes to round $1$. If it gets in the way of somebody there, that match goes to round $2$. So you walk along a chain in which rounds $1$ and $2$ take turns, and swap them all. The chain ends somewhere, and nobody is worse off than before.</p>

<h3 id="delta-or-delta-plus-one">When One More Is Needed</h3>
<p>Now five teams, and each plays against each. Everybody has four matches. But four rounds are not enough. In each round two matches can go on, and one team is left over. There are ten matches, so it takes five rounds:</p>
<table class="steps words">
<thead><tr><th>round</th><th colspan="2">matches</th><th>has a rest</th></tr></thead>
<tbody>
<tr><td>1</td><td>Bob – Eva</td><td>Cleo – Dan</td><td>Ann</td></tr>
<tr><td>2</td><td>Ann – Cleo</td><td>Dan – Eva</td><td>Bob</td></tr>
<tr><td>3</td><td>Ann – Eva</td><td>Bob – Dan</td><td>Cleo</td></tr>
<tr><td>4</td><td>Ann – Bob</td><td>Cleo – Eva</td><td>Dan</td></tr>
<tr><td>5</td><td>Ann – Dan</td><td>Bob – Cleo</td><td>Eva</td></tr>
</tbody>
</table>
<p>With an even number of teams that can't happen, because nobody has to be left over. And yet there are nasty cases there too. Here ten teams have three matches each. You can try as long as you like, three rounds are never enough:</p>
<img src="img/petersen.svg" alt="ten teams, five in an outer ring and five in a star inside it, each joined to three others; the fifteen matches have the numbers 1 to 4 for their rounds, and no team has the same number twice"/>
<p>A computer has tried all possibilities. With a fourth round it works. The numbers say in which round each match is played.</p>

<h3 id="fans-and-paths">Why One More Is Always Enough</h3>
<p>If there is one round more than the busiest team has matches, every team has a round in which it is free. That is the room you need for moving things about.</p>
<p>Say Cleo and Dan can't find a common round. Then try the chain from above. Sometimes it is no use, because the chain ends with Cleo herself and spoils her free round again. For this case there is a second trick. Cleo's other matches each move on by one place, as on a crowded bench, until one of them can take a round that nobody needs. Together the two tricks always help.</p>
<p>For $300$ teams with $13{,}442$ matches that took a third of a second. In $3{,}000$ random tournaments there was never more than one extra round. If you just take the first free round for each match and never move anything, you often need several more.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on who plays whom:</p>
<ul>
<li><b>Any list of matches.</b> Take this. You need one round more than necessary at most.</li>
<li><b>Everybody against everybody.</b> Then you don't need a method. Let one team stand still and the others move round the table by one place each time.</li>
<li><b>Two groups, and nobody plays in their own.</b> With teachers and classes it is like that. Then no extra round is ever needed, and <a href="../hopcroft-karp/index.html">pairs</a> show you how.</li>
<li><b>Not the matches but the teams get colours,</b> so that no two who play each other have the same. That is another question, and a much harder one. See <a href="../inclusion-exclusion/index.html#colouring">three exam days</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Whether the extra round is really necessary is hard to say.</b> For that nobody knows a quick way. If you want to be sure, you have to try very much.</p>
<p><b>Two teams that play each other twice.</b> Then one more round may not be enough. With $m$ matches between the same two you may need $m$ more.</p>
<p><b>There aren't enough pitches.</b> Here any number of matches can go on at the same time. If you have only three pitches, you may need more rounds.</p>
<p><b>Swap the whole chain.</b> If you stop halfway, somebody has two matches in the same round.</p>
<p>Vadim Vizing proved it in 1964. Jayadev Misra and David Gries made short instructions out of it in 1992. In books the rounds are colours for the edges of a graph.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>plan(matches) {
  rounds <- most matches of any team, and one more
  for each match of u and v {
    bench <- [v]
    while u has a match with some w not on the bench
          in a round when the last there is free
      put w on the bench
    c <- a round in which u is free
    d <- a round when the last on the bench is free
    swap c and d along the chain of matches from u
      whose rounds are d, c, d, c, ...
    keep the bench only up to somebody who is free
      in d now, call him last
    everybody on the bench before last takes over
      the round of the next one
    u and last play in round d
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Here teams play each other at random. Matches in the same round have the same colour. Below you see how many rounds are needed if matches are moved, and how many if each simply takes the first free round. Take many teams and many matches. How large does the difference get?</p>
'''
demo_js = ESC + r'''

const EC_COLS = ['blue', 'red', 'darkgreen', 'darkorange', 'purple', 'teal', 'brown', 'navy', 'gold', 'gray', 'saddlebrown', 'green'];
function ecNew() {
    const n = Number(document.getElementById('ecn').value), p = Number(document.getElementById('ecp').value), E = [];
    for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < p) E.push([u, v]);
    const r = misraGries(n, E), g = greedyEdgeColouring(n, E), P = i => [190 + 140 * Math.cos(2 * Math.PI * i / n - Math.PI / 2), 160 + 140 * Math.sin(2 * Math.PI * i / n - Math.PI / 2)];
    let svg = '<svg viewBox="0 0 380 320" width="380" height="320" xmlns="http://www.w3.org/2000/svg">';
    E.forEach(([u, v], i) => { const a = P(u), b = P(v); svg += '<line x1="' + a[0].toFixed(1) + '" y1="' + a[1].toFixed(1) + '" x2="' + b[0].toFixed(1) + '" y2="' + b[1].toFixed(1) + '" stroke="' + EC_COLS[r.colour[i] % EC_COLS.length] + '" stroke-width="2.2"/>'; });
    for (let i = 0; i < n; i++) { const a = P(i); svg += '<circle cx="' + a[0].toFixed(1) + '" cy="' + a[1].toFixed(1) + '" r="5" fill="white" stroke="black"/>'; }
    document.getElementById('ecfig').innerHTML = svg + '</svg>';
    document.getElementById('ecout').textContent = n + ' teams play ' + E.length + ' matches, and the busiest has ' + r.maxDegree + '. With moving there are ' + r.colours + ' rounds, and without ' + g.colours + '.';
}
'''
demo_html = r'''
<div id="demo">
  <p><label>teams <select id="ecn" onchange="ecNew()"><option>8</option><option selected>10</option><option>14</option></select></label>
  <label>matches <select id="ecp" onchange="ecNew()"><option value="0.3">few</option><option value="0.5" selected>half of all</option><option value="0.8">most</option></select></label>
  <button onClick="ecNew()">Another tournament</button></p>
  <div id="ecfig"></div>
  <p id="ecout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0020-0190(92)90041-S">A Constructive Proof of Vizing\'s Theorem</a> - Misra and Gries (1992), Information Processing Letters.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/0210055">The NP-Completeness of Edge-Coloring</a> - Holyer (1981), SIAM Journal on Computing: $\\Delta$ or $\\Delta + 1$ is hard to tell apart.</li>',
]
page('edge-colouring/index.html', "Edge Colouring: Vizing's Theorem by Misra-Gries", body, 'cores/edge-colouring.js', demo_js, demo_html, 'ecNew();', further)
