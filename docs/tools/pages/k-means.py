import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A city wants to build three fire stations. Where should they stand?</p>
<p>Put them anywhere to begin with. Every house belongs to the nearest station. Now move each station to the middle of its houses. After that some houses are nearer to another one, so do it again. After a few rounds nothing moves any more.</p>
<p>That is all, and it is one of the most used methods there is. Shops find groups of similar customers with it. A photo with millions of colours becomes one with sixteen. And a search through billions of pictures first asks which group is the nearest.</p>
<p>Stuart Lloyd described it in 1957. It has one weakness. How good the places are depends on where you began. Fifty years later David Arthur and Sergei Vassilvitskii found a small repair for that.</p>
<p>I like it because a simple rule gets you nearly all the way, and one more line does the rest.</p>

<h3 id="lloyds-algorithm">Four Houses and Two Stations</h3>
<p>Four houses stand along a road, at kilometre $1$, $2$, $9$ and $10$. You put the stations at $1$ and $2$. That is a bad beginning, but see what happens:</p>
<table class="steps">
<thead><tr><th>stations</th><th>houses of the first</th><th>houses of the second</th><th>cost</th></tr></thead>
<tbody>
<tr><td>1 and 2</td><td>1</td><td>2, 9, 10</td><td>113</td></tr>
<tr><td>1 and 7</td><td>1, 2</td><td>9, 10</td><td>14</td></tr>
<tr><td>1.5 and 9.5</td><td>1, 2</td><td>9, 10</td><td class="result">1</td></tr>
</tbody>
</table>
<p>In the first row the second station has the houses $2$, $9$ and $10$. Their middle is $7$, so it moves there. Now house $2$ is nearer to the other one. In the third row nothing changes any more.</p>
<p><b>The cost</b> is the square of each distance, added up. In the second row that is $0 + 1 + 4 + 9 = 14$. A house that is twice as far away counts four times as much.</p>
<p><b>It can only go down.</b> If a house changes to a nearer station, its part gets smaller. And the middle of the houses is exactly the place where the sum of the squares is the smallest. So both steps make it better or leave it as it is. It can't go round in circles, and usually it stops after a few dozen rounds.</p>

<h3 id="stuck">When It Gets Stuck</h3>
<p>Here are four groups and four stations, twice with the same points:</p>
<img src="img/stuck.svg" alt="four groups of points; on the left two crosses share one group and one cross stands between two others; on the right there is one cross in each group"/>
<p>On the left two stations share one group. A third one stands between two groups and serves both. Everybody can see how to do it better. But no station can jump over to the other side, because all the points there are nearer to somebody else. So the rule stops, and it stays bad for ever.</p>

<h3 id="k-means-plus-plus">Start Far Apart</h3>
<p>So choose the beginning with care. Put the first station at any house. For each house, take the square of the distance to the nearest station so far. Then draw the next place by chance, and give each house as many lots as this square.</p>
<p>Take the road again, with the first station at $1$:</p>
<table class="steps">
<thead><tr><th>house</th><th>distance</th><th>lots</th></tr></thead>
<tbody>
<tr><td>1</td><td>0</td><td>0</td></tr>
<tr><td>2</td><td>1</td><td>1</td></tr>
<tr><td>9</td><td>8</td><td class="result">64</td></tr>
<tr><td>10</td><td>9</td><td class="result">81</td></tr>
</tbody>
</table>
<p>$145$ of the $146$ lots are on the other side. So the second station almost certainly goes there.</p>
<p><b>Why not simply take the farthest house?</b> Because that is often a lonely one, far outside. A whole group together has more lots than one lonely house.</p>
<p>This is called k-means++. On $25$ random maps the usual method ended $4.67$ times as expensive as the true groups when it began at random places, and $1.37$ times with this beginning. Libraries do it by default today.</p>

<h3 id="choosing-k-and-other-limits">How Many Groups?</h3>
<p>You have to say the number yourself. The cost can't tell you, because it always gets smaller with more stations. With one at every house it is zero.</p>
<p>Try $1, 2, 3, 4$ and so on, and look at how much each new one helps. At first a lot, and then suddenly hardly at all. Take the number where that happens. Often it is even better to ask what you need. If you want to print shirts in three sizes, take three.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p>The rule is simple, but your data may not be:</p>
<ul>
<li><b>Bring everything to the same scale.</b> Age goes from $0$ to $100$ and income to $100{,}000$. Then only the income counts. Divide each by its usual spread first.</li>
<li><b>The groups must be round and of similar size.</b> Two long thin groups side by side get cut in the wrong way. For that take a method that follows dense places, such as DBSCAN.</li>
<li><b>Lonely points pull hard</b>, because of the squares. Look at them first, and perhaps take them out.</li>
<li><b>Run it several times</b> from different beginnings, and keep the cheapest result.</li>
<li><b>Millions of points.</b> Take a few hundred random ones in each round, and move the stations only a little. That is nearly as good and much faster.</li>
</ul>
<p><b>There is always some result.</b> Even if there are no groups at all, you get $k$ of them. So look at the picture before you believe it.</p>
<p>To find the very best places is hard, even on a flat map. Only along a road is there a fast way, and it is in <a href="../divide-and-conquer-dp/index.html">Divide and Conquer DP Optimisation</a>. If you want one middle and care about distances and not squares, you need another method again.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>begin(points, k) {
  S <- one random point
  while S has fewer than k places {
    for each point x:
      lots[x] <- distance^2 to the nearest in S
    draw a point by its lots, add it to S
  }
  return S
}

k_means(points, S) {
  repeat {
    give every point to its nearest place in S
    move every place to the average of its points
  } until nobody changes sides
  return S
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Put the stations at random places, or far apart, and go step by step. Watch the cost fall. Try the random beginning a few times, and sooner or later you see it get stuck.</p>
'''
demo_js = ESC + r'''

let kmP = [], kmC = [], kmK = 6, kmIt = 0;
function kmNew() {
    kmK = Number(document.getElementById('kmk').value); kmP = [];
    for (let c = 0; c < kmK; c++) { const mx = 30 + Math.random() * 420, my = 30 + Math.random() * 260; for (let i = 0; i < 40; i++) { const a = Math.random() * 2 * Math.PI, rr = 22 * Math.sqrt(-2 * Math.log(Math.random() || 1e-9)) / 2; kmP.push([mx + rr * Math.cos(a), my + rr * Math.sin(a)]); } }
    kmSeed('plusplus');
}
function kmSeed(kind) { kmC = kind === 'plusplus' ? seedPlusPlus(kmP, kmK) : seedRandom(kmP, kmK); kmIt = 0; kmDraw(); }
function kmStep(all) { for (let t = 0; t < (all ? 100 : 1); t++) { const s = lloydStep(kmP, kmC), same = s.centres.every((c, j) => c[0] === kmC[j][0] && c[1] === kmC[j][1]); kmC = s.centres; kmIt++; if (same) break; } kmDraw(); }
function kmDraw() {
    const cols = ['#2962ff', '#d63031', '#2e7d32', '#e67e22', '#8e24aa', '#00838f', '#6d4c41', '#c2185b', '#7cb342', '#5c6bc0'];
    let svg = '<svg viewBox="0 0 480 320" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" aria-label="points and centres">';
    kmP.forEach(p => { const j = nearest(p, kmC)[0]; svg += '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="2.6" fill="' + cols[j % cols.length] + '"/>'; });
    kmC.forEach(c => svg += '<path d="M' + (c[0] - 7) + ',' + (c[1] - 7) + ' L' + (c[0] + 7) + ',' + (c[1] + 7) + ' M' + (c[0] - 7) + ',' + (c[1] + 7) + ' L' + (c[0] + 7) + ',' + (c[1] - 7) + '" stroke="currentColor" stroke-width="3"/>');
    document.getElementById('kmfig').innerHTML = svg + '</svg>';
    document.getElementById('kmnote').textContent = kmP.length + ' points, k = ' + kmK + ', after ' + kmIt + (kmIt === 1 ? ' iteration' : ' iterations') + ': cost ' + Math.round(cost(kmP, kmC)).toLocaleString('en-US') + '.';
}
'''
demo_html = r'''
<div id="demo">
  groups <select id="kmk" onchange="kmNew()"><option>3</option><option selected>6</option><option>10</option></select>
  <button onClick="kmNew()">New points</button> <button onClick="kmSeed('random')">Begin at random</button> <button onClick="kmSeed('plusplus')">Begin far apart</button>
  <button onClick="kmStep()">One step</button> <button onClick="kmStep(true)">Run to the end</button>
  <div id="kmfig"></div>
  <p id="kmnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/TIT.1982.1056489">Least Squares Quantization in PCM</a> - Lloyd (1982), IEEE Transactions on Information Theory; written at Bell Labs in 1957.</li>',
 '<li><a rel="external" href="https://theory.stanford.edu/~sergei/papers/kMeansPP-soda.pdf">k-means++: The Advantages of Careful Seeding</a> - Arthur and Vassilvitskii (2007), SODA.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/j.tcs.2010.05.034">The Planar k-Means Problem Is NP-Hard</a> - Mahajan, Nimbhorkar and Varadarajan (2012), Theoretical Computer Science.</li>',
 '<li><a rel="external" href="https://doi.org/10.14778/2180912.2180915">Scalable K-Means++</a> - Bahmani, Moseley, Vattani, Kumar and Vassilvitskii (2012), VLDB: k-means||.</li>',
]
page('k-means/index.html', 'k-means and k-means++', body, 'cores/k-means.js', demo_js, demo_html, 'kmNew();', further)
