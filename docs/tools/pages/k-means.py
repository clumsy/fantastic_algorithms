import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A city wants to build three fire stations. Put them anywhere to begin with. Every
house belongs to the nearest station. Now move each station to the middle of its
houses. Some houses are then nearer to another one, so do it again. After a few
rounds nothing moves any more. Whether the places are good depends on where you
began.</p>
<p>This post describes $k$-means clustering: Lloyd's algorithm, which finds $k$ centres that locally minimise the sum of squared
distances from every point to its nearest centre, and $k$-means++, the seeding of Arthur and Vassilvitskii (2007) that makes it
reliable.</p>
<p>$k$-means is the default first step for grouping data: customer segments, colour palettes that reduce an image to $k$
colours, the codebooks of vector quantisation, and the coarse cells that approximate nearest-neighbour indexes use to search
billions of embeddings. Lloyd's algorithm is a few lines and fast, but it only finds a local minimum, and a bad start can leave it
far from the best.</p>
<p>I like $k$-means++ because a one-line change to how the first centres are drawn turns "usually fine" into a
proven guarantee.</p>

<h3 id="lloyds-algorithm">Lloyd's Algorithm</h3>
<p>Start with $k$ centres. Assign every point to its nearest centre, then move every centre to the mean of the points assigned to it,
and repeat until the assignment stops changing. Both steps lower the cost
$\sum_i \min_j |x_i - c_j|^2$: reassigning a point to a nearer centre lowers its term, and the mean is the point that minimises
the sum of squared distances to a set.</p>
<p>Take the points $1, 2, 9, 10$ and start with the centres $1$ and $2$. Then $2$, $9$ and $10$ go to the second one, which
moves to $7$. Now $2$ is closer to the first, so the groups are $1, 2$ and $9, 10$, with centres $1.5$ and $9.5$, and
nothing changes any more.</p>
<p>There are finitely many assignments, so it stops, usually within a few dozen rounds; each
round costs $O(nkd)$ for $n$ points in $d$ dimensions.</p>
<p>What it stops at is a local minimum. With two starting centres in one well-separated group and none in another, it can never
move one across, because every point of the empty group is closer to some other centre:</p>
<img src="img/stuck.svg" alt="left: four blobs of points after Lloyd's algorithm from a bad start: two centres share the top-left blob and one centre sits between the two blobs on the right; right: from a k-means++ start, one centre in each blob" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="k-means-plus-plus">k-means++</h3>
<p>Pick the first centre uniformly from the points. Then pick each next centre at random from the points, with probability
proportional to $D(x)^2$, the squared distance from $x$ to the nearest centre chosen so far. Points in a blob that already has a
centre are close to it and rarely chosen; a blob without a centre is far away and attracts the next pick. Arthur and Vassilvitskii
proved that the expected cost of the seeding alone is within a factor $8(\ln k + 2)$ of the optimum, for any data, and Lloyd's
iterations can only lower it.</p>
<p>In the demo's tests, on $25$ random blobs, the $k$-means++ seeding before any iteration cost $2.7$ times the true clustering, against
$22$ times for $k$ random points; after Lloyd's algorithm the ratios were $1.37$ and $4.67$. On points on a line, where clusters are
runs of the sorted points and <a href="../divide-and-conquer-dp/index.html">Divide and Conquer DP Optimisation</a> finds the exact optimum, the best of
five $k$-means++ runs reached it in $75$ of $100$ cases. Finding the optimum in general is NP-hard, even in the plane, so restarts and
better seeds are the practical answer.</p>

<h3 id="choosing-k-and-other-limits">Choosing k and Other Limits</h3>
<p>The cost always falls as $k$ grows, so it cannot choose $k$ by itself; the usual heuristics look for an elbow in the curve or compare
silhouettes. $k$-means assumes round clusters of similar size, because it splits space into the Voronoi cells of the centres, and it is
sensitive to outliers, which squared distances pull hard. For elongated or nested clusters, density-based methods such as DBSCAN or a
mixture of Gaussians fit better. For very large data, mini-batch $k$-means updates the centres from small random samples, and
$k$-means$\|$ draws many centres per round instead of one to parallelise the seeding.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>kmeans_plus_plus_seed(P, k) {
  C <- [a uniformly random point of P]
  while |C| < k {
    D[x] <- min over c in C of |x - c|^2, for every x
    C <- C + [x drawn with probability D[x] / sum D]
  }
  return C
}

lloyd(P, C) {
  repeat until the assignment does not change {
    assign every point to its nearest centre
    move every centre to the mean of its points
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Draw random blobs, seed the centres randomly or with $k$-means++, and step through Lloyd's algorithm. The cost is shown after every
step; try several random seedings to see Lloyd's algorithm get stuck.</p>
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
  k <select id="kmk" onchange="kmNew()"><option>3</option><option selected>6</option><option>10</option></select>
  <button onClick="kmNew()">New blobs</button> <button onClick="kmSeed('random')">Random seeds</button> <button onClick="kmSeed('plusplus')">k-means++ seeds</button>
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
