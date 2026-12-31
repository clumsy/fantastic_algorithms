import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Every shift in a hospital needs at least two nurses and has room for at most four. Who works when?</p>
<p>There are good programs that send things through a network, such as water through pipes or nurses into shifts. All of them understand "at most four". None of them understands "at least two". They might leave the night shift empty and call it a solution.</p>
<p>So how do you tell the program about the two? You don't. You put two nurses on every shift yourself, without asking anybody. Then you let the program sort out who is missing where.</p>
<p>This trick turns up in many plans. A lorry must not drive half empty, a supplier has a contract for a minimum, and a course needs at least five people. Alan Hoffman worked out in 1960 when such a plan is possible at all.</p>
<p>I like it because you begin by doing something wrong on purpose, and then you let somebody else tidy up.</p>

<h3 id="seven-nurses">Seven Nurses</h3>
<p>Team $1$ has four nurses, for the early or the late shift. Team $2$ has three, for the late or the night shift. All of them want to work today. The early shift takes $2$ to $3$, the late one $2$ to $4$, and the night $2$ to $3$.</p>
<p><b>First the minimum.</b> Write two empty lines on every shift. That makes six places that must be filled. Now it is a normal puzzle. The early shift can only ask team $1$, and the night shift only team $2$:</p>
<table class="steps">
<thead><tr><th>shift</th><th>must</th><th>may</th><th>team 1</th><th>team 2</th></tr></thead>
<tbody>
<tr><td>early</td><td>2</td><td>1 more</td><td>2</td><td></td></tr>
<tr><td>late</td><td>2</td><td>2 more</td><td>2</td><td class="result">+1</td></tr>
<tr><td>night</td><td>2</td><td>1 more</td><td></td><td>2</td></tr>
</tbody>
</table>
<p>The six lines are full, and one nurse of team $2$ is left. She goes to a shift that still has room. Done.</p>
<p><b>What if the night shift needs four?</b> Then one line stays empty, because team $2$ has only three. So you know that there is no plan, and you even know where it fails.</p>

<h3 id="the-reduction">One Pipe</h3>
<p>In a larger network a minimum can be anywhere, and not only at the end. So look at a single pipe from $u$ to $v$. It must carry at least $2$ and at most $5$:</p>
<img src="img/reduction.svg" alt="left: a pipe from u to v that must carry 2 to 5; right: the same pipe with room for 3 more, a new source S that gives 2 to v, and a new drain T that takes 2 from u"/>
<p>Send the $2$ through at once. Now three things have changed:</p>
<ol>
<li>The pipe has room for only $3$ more.</li>
<li>At $v$ two units have arrived that nobody has taken on. So $v$ has $2$ too many.</li>
<li>From $u$ two units have left that nobody has brought. So $u$ has $2$ too few.</li>
</ol>
<p><b>Do that for every pipe, and add up for each place.</b> Often much of it cancels. A place with one pipe in and one pipe out, both with a minimum of $2$, has nothing too many and nothing too few.</p>
<p><b>Then let a normal program settle the rest.</b> Add a new source $S$ that hands out what is too many, and a new drain $T$ that collects what is too few. Ask for the largest flow from $S$ to $T$, for example with <a href="../dinic/index.html">Dinic's method</a>. If everything gets through, the books are balanced. Add the first $2$ back on every pipe, and you have a plan that keeps all the limits.</p>
<p>If something is left over, no plan exists.</p>

<h3 id="the-largest-flow">As Much as Possible, or as Little</h3>
<p>Now you have <em>some</em> plan. But perhaps you want to send as much as possible from $s$ to $t$.</p>
<p>During the repair, let everything that arrives at $t$ go back to $s$ through an extra pipe. Then it goes round in a circle, and each place gets as much as it gives.</p>
<p>After that, take the extra pipe away and look for more ways from $s$ to $t$ in what is still free. This can never break a minimum, because the first $2$ are no longer in the network. Nobody can take them away.</p>
<p><b>For as little as possible</b>, do the opposite. Look for ways from $t$ back to $s$, and send back as much as you can. That is the smallest number of buses that still serves every line.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>Wherever a rule says "at least":</p>
<ul>
<li><b>Shifts and courses.</b> At least so many, at most so many.</li>
<li><b>Rounding a table.</b> A report says $0.6 + 1.7 = 2.3$. Rounded one by one that becomes $1 + 2 = 2$, and readers complain. Let every number go up or down, and also every sum in every row and column. Each of them is a pipe with a minimum and a maximum that are one apart. There is always a solution, here $1 + 1 = 2$.</li>
<li><b>Buses and planes.</b> Every trip must be made at least once. With how few machines can you do it?</li>
</ul>
<p><b>If it also costs money</b>, and you want the cheapest plan, the first step is the same. Then take <a href="../min-cost-flow/index.html">Minimum-Cost Flow</a> for the rest.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Check that the minimum isn't above the maximum.</b> It sounds silly, but tables with typing errors are common.</p>
<p><b>Don't forget the extra pipe</b> from $t$ to $s$. Without it, the program believes that nothing may leave $s$ and nothing may arrive at $t$, and says that there is no plan.</p>
<p><b>Say why it is impossible.</b> "No plan" helps nobody. Look at the places where something is left over, and name them.</p>
<p><b>People aren't water.</b> The numbers come out whole, so no nurse is cut in half. But if a rule says "Ann only together with Bob", this method can't do it.</p>
<p>We compared it with trying everything on $1{,}500$ small random networks, and it was right each time. In books a flow that goes round in circles is called a circulation, and the minimum of a pipe is its lower bound.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>any_plan(pipes, s, t) {
  H <- a new network, with S and T added
  for each pipe u -> v with least, most {
    add u -> v with room most - least to H
    extra[v] <- extra[v] + least
    extra[u] <- extra[u] - least
  }
  add t -> s with room without end to H
  for each place v {
    if extra[v] > 0: add S -> v, room extra[v]
    if extra[v] &lt; 0: add v -> T, room -extra[v]
  }
  send as much as possible from S to T
  if a pipe from S isn't full: return no plan
  return least + what H carries, for each pipe
}

largest_plan(pipes, s, t) {
  any_plan(pipes, s, t)
  a <- what t -> s carries
  take away t -> s, S and T
  return a + the largest flow from s to t
             in what is still free
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each pipe has a minimum and a maximum in brackets. The number before them is what it carries in the largest plan. Red pipes are full. Sometimes there is no plan at all, and then the page says so.</p>
'''
demo_js = ESC + r'''

function flNet() {
    const n = 6, E = [], seen = new Set();
    for (let i = 0; i < 30 && E.length < 9; i++) { const u = Math.floor(Math.random() * (n - 1)), v = u + 1 + Math.floor(Math.random() * (n - 1 - u)); if (seen.has(u + ',' + v)) continue; seen.add(u + ',' + v); const lo = Math.random() < 0.4 ? 1 + Math.floor(Math.random() * 3) : 0; E.push([u, v, lo, lo + 1 + Math.floor(Math.random() * 6)]); }
    return E;
}
function flNew() {
    const n = 6; let E = flNet(), r = maxFlowWithLowerBounds(n, E, 0, n - 1);
    for (let k = 0; k < 20 && !r && Math.random() < 0.75; k++) { E = flNet(); r = maxFlowWithLowerBounds(n, E, 0, n - 1); }   // mostly feasible networks
    const XY = [[30, 150], [150, 50], [150, 250], [330, 50], [330, 250], [450, 150]], P = i => XY[i];
    let svg = '<svg viewBox="0 0 480 300" width="100%" style="max-width: 600px;" xmlns="http://www.w3.org/2000/svg"><defs><marker id="flar" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="gray"/></marker></defs>';
    E.forEach(([u, v, lo, hi], i) => {
        const a = P(u), b = P(v), dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), nx = -dy / L * 9, ny = dx / L * 9;
        const f = r ? r.flow[i] : null, col = r && f > 0 ? (f === hi ? 'red' : 'blue') : 'gray';
        svg += '<line x1="' + (a[0] + dx / L * 15).toFixed(1) + '" y1="' + (a[1] + dy / L * 15).toFixed(1) + '" x2="' + (b[0] - dx / L * 15).toFixed(1) + '" y2="' + (b[1] - dy / L * 15).toFixed(1) + '" stroke="' + col + '" stroke-width="1.6" marker-end="url(#flar)"/>';
        svg += '<text x="' + (a[0] + dx * 0.35 + nx).toFixed(1) + '" y="' + (a[1] + dy * 0.35 + ny + 4).toFixed(1) + '" font-size="13" paint-order="stroke" stroke="white" stroke-width="4" text-anchor="middle" fill="' + col + '">' + (r ? f + ' ' : '') + '[' + lo + ',' + hi + ']</text>';
    });
    for (let i = 0; i < n; i++) { const a = P(i); svg += '<circle cx="' + a[0] + '" cy="' + a[1] + '" r="14" fill="white" stroke="black"/><text x="' + a[0] + '" y="' + (a[1] + 5) + '" font-size="14" text-anchor="middle">' + (i === 0 ? 's' : i === n - 1 ? 't' : i) + '</text>'; }
    document.getElementById('flfig').innerHTML = svg + '</svg>';
    document.getElementById('flout').textContent = r ? 'All limits are kept, and ' + r.value + ' units get from s to t. More is not possible.' : 'There is no plan. Some place must take more than it can pass on, or give more than it gets.';
}
'''
demo_html = r'''
<div id="demo">
  <p><button onClick="flNew()">New network</button></p>
  <div id="flfig"></div>
  <p id="flout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/graph/flow_with_demands.html">Flows with Demands</a> - cp-algorithms, the same reduction with code.</li>',
 '<li><a rel="external" href="https://doi.org/10.1515/9781400875184">Flows in Networks</a> - Ford and Fulkerson (1962), Princeton University Press, feasibility theorems for bounded flows.</li>',
]
page('flows-with-lower-bounds/index.html', 'Flows with Lower Bounds: Circulations and Demands', body, 'cores/flows-with-lower-bounds.js', demo_js, demo_html, 'flNew();', further)
