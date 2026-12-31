import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Three friends move into a flat with three rooms. One room is large, one has a balcony, and one is small. Everybody wants the large one. Who gets which?</p>
<p>They could argue about it for a whole evening. Or they hold an auction. Everybody bids for the room that is the best deal for them. If somebody else bids more, they are out and bid again, perhaps for another room.</p>
<p>That sounds like a fight in which everyone thinks only of themselves. But if they keep to one small rule, something wonderful comes out. Of all six ways to share out the rooms, it is the one with which all together are happiest.</p>
<p>The same happens when radars have to be given to planes, taxis to passengers or jobs to machines, with thousands at a time.</p>
<p>I like it because nobody has a plan. The plan comes about by itself.</p>

<h3 id="bidding">Three Rooms</h3>
<p>First everybody writes down how many euros a month each room is worth to them:</p>
<table class="steps">
<thead><tr><th></th><th>large</th><th>balcony</th><th>small</th></tr></thead>
<tbody>
<tr><td>Ann</td><td>100</td><td>80</td><td>40</td></tr>
<tr><td>Bob</td><td>90</td><td>50</td><td>30</td></tr>
<tr><td>Cleo</td><td>80</td><td>60</td><td>50</td></tr>
</tbody>
</table>
<p>At the beginning each room costs nothing. Ann begins. The large room is worth $100$ to her and the balcony $80$. So the large one is $20$ better. She can go up by $20$, and it is still as good as her second choice. <b>So she bids just that, plus one euro.</b> Now the large room costs $21$.</p>
<p>Bob looks at the large room. It is worth $90$ to him, but it costs $21$. So $69$ are left. Here is what is left for each room, and what they bid:</p>
<table class="steps words">
<thead><tr><th></th><th>large</th><th>balcony</th><th>small</th><th>the bid</th></tr></thead>
<tbody>
<tr><td>Ann</td><td><b>100</b></td><td>80</td><td>40</td><td>large for 21</td></tr>
<tr><td>Bob</td><td><b>69</b></td><td>50</td><td>30</td><td>large for 41, Ann is out</td></tr>
<tr><td>Cleo</td><td>39</td><td><b>60</b></td><td>50</td><td>balcony for 11</td></tr>
<tr><td>Ann</td><td>59</td><td><b>69</b></td><td>40</td><td>balcony for 22, Cleo is out</td></tr>
<tr><td>Cleo</td><td>39</td><td>38</td><td><b>50</b></td><td class="result">small for 12</td></tr>
</tbody>
</table>
<p>After five bids everybody has a room, and it is over. Bob has the large one, Ann the balcony and Cleo the small one:</p>
<img src="img/auction.svg" alt="the table of what each room is worth to Ann, Bob and Cleo; the rooms they get are blue, large for Bob, balcony for Ann and small for Cleo; below each room its price, 41, 22 and 12"/>
<p>Together the rooms are worth $90 + 80 + 50 = 220$ to them. If Ann had kept the large one, it would be $200$ at best.</p>

<h3 id="why-it-is-optimal">Why Nothing Is Better</h3>
<p>Look at the prices at the end, $41$, $22$ and $12$. At these prices everybody has the best deal for themselves, give or take one euro. That is what the rule is for.</p>
<p>Now imagine any other way to share out the rooms. Nobody would get a better deal, by one euro at most. And the prices together stay the same, because all three rooms are still given out. So all together can be better off by three euros at most.</p>
<p>But all our numbers are full tens. Another plan would have to be better by at least ten. So there is none.</p>
<p>In general you need a step so small that all steps together are less than the smallest difference. With $n$ people and whole numbers that is $1/(n+1)$.</p>

<h3 id="why-it-ends">Does It Ever End?</h3>
<p>Every bid makes a room dearer by at least one euro. Prices never fall. At some point even the best room is so dear that nobody wants it any more, and they turn to one that nobody has bid for yet. As soon as every room has had a bid, everybody has one.</p>
<p>That is what the one euro is for. Suppose two rooms are equally good for two people. Without the euro they would bid $0$ more each time, and push each other out for ever.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>There are two well-known ways to share things out like this:</p>
<ul>
<li><b>Up to a few thousand, and you want a promise how long it takes.</b> See <a href="../hungarian/index.html">four friends and four jobs</a>.</li>
<li><b>Very many, and each only wants a few of the things.</b> Take the auction. It is often quicker then, and many can bid at the same time on many computers.</li>
<li><b>It only matters that everybody gets something,</b> not how good it is. See <a href="../hopcroft-karp/index.html">helpers at the party</a>.</li>
<li><b>There are only wishes and no numbers.</b> See <a href="../gale-shapley/index.html">doctors and hospitals</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>A tiny step makes it slow.</b> If two people want the same thing, the price goes up by tiny steps until one gives in. So begin with large steps and take the prices over into the next round with smaller ones.</p>
<p><b>As many things as people.</b> If there are more rooms than friends, the proof no longer holds, because a room could be left over with a price. Then add people who don't care.</p>
<p><b>It should be cheap, not valuable?</b> Then turn the numbers round. What costs $30$ is worth $-30$.</p>
<p><b>It isn't a real auction.</b> Here everybody says honestly what a thing is worth to them. With real money some people would bluff.</p>
<p>Dimitri Bertsekas thought of it in 1979. The one euro is called epsilon in books, and the task the assignment problem.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>auction(worth) {
  price[every room] <- 0
  nobody has a room
  while somebody has no room {
    i <- one of them
    for each room j
      left[j] <- worth[i][j] - price[j]
    best <- the room with the most left
    second <- how much is left for the next best one
    price[best] <- price[best]
                 + (left[best] - second) + step
    whoever had this room is out
    i gets it
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Here everybody has made up their numbers at random. Go through it bid by bid. The prices stand below in grey, and whoever is bidding has an orange edge. With more people, how often is somebody pushed out?</p>
'''
demo_js = ESC + r'''

const AU_CODE = ['somebody without a room bids for the best deal', '  it goes up by the lead over the second best, and a bit', '  whoever had it is out', 'everybody has a room'];
let auPlayer = null, auA = [];
function auDraw(f) {
    const n = auA.length, C = Math.min(44, Math.floor(300 / n));
    let svg = '<svg viewBox="0 0 480 ' + (n * C + 50) + '" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="what each room is worth to each person, who has which, and the prices">';
    for (let i = 0; i < n; i++) {
        svg += '<text x="16" y="' + (20 + i * C + C / 2 + 4) + '" font-size="12">' + String.fromCharCode(65 + i) + '</text>';
        for (let j = 0; j < n; j++) {
            const own = f.obj[i] === j, hot = f.i === i && f.j === j;
            svg += '<rect x="' + (30 + j * C) + '" y="' + (20 + i * C) + '" width="' + C + '" height="' + C + '" fill="' + (own ? '#dde6ff' : 'none') + '" stroke="' + (hot ? 'darkorange' : own ? 'blue' : '#999999') + '" stroke-width="' + (hot ? 2.5 : own ? 2 : 0.6) + '"/><text x="' + (30 + j * C + C / 2) + '" y="' + (20 + i * C + C / 2 + 4) + '" text-anchor="middle" font-size="' + Math.min(13, C / 2.5) + '">' + auA[i][j] + '</text>';
        }
    }
    for (let j = 0; j < n; j++) svg += '<text x="' + (30 + j * C + C / 2) + '" y="' + (20 + n * C + 16) + '" text-anchor="middle" font-size="' + (n > 7 ? 10 : 13) + '" fill="gray">' + (f.price[j] / (n + 1)).toFixed(1) + '</text>';
    svg += '<g transform="translate(' + (40 + n * C) + ',' + (20 + n * C + 16) + ')">' + /*text 13 gray start price*/'' + '</g>';
    return svg + '</svg>';
}
function auRun() {
    const n = +document.getElementById('aun').value;
    auA = Array.from({ length: n }, () => Array.from({ length: n }, () => Math.floor(Math.random() * 20)));
    const N = (i) => String.fromCharCode(65 + i), frames = [{ line: 0, obj: new Array(n).fill(-1), price: new Array(n).fill(0), i: -1, j: -1, note: n + ' people and ' + n + ' rooms. All prices are 0.' }];
    const res = auction(auA, b => frames.push({ line: b.old >= 0 ? 2 : 1, obj: b.obj, price: b.price, i: b.i, j: b.j, note: N(b.i) + ' bids for room ' + (b.j + 1) + ', ' + (b.inc / (n + 1)).toFixed(1) + ' more than before.' + (b.old >= 0 ? ' ' + N(b.old) + ' is out.' : '') }));
    const best = n <= 8 ? bestAssignmentBrute(auA) : null;
    frames.push({ ...frames[frames.length - 1], line: 3, i: -1, j: -1, note: 'After ' + res.bids + ' bids the rooms are worth ' + res.total + ' in all.' + (best !== null ? ' Trying every plan gives ' + best + ' as the best.' : '') });
    if (!auPlayer) auPlayer = new Player(document.getElementById('auplayer'), { code: AU_CODE, frames: [], draw: auDraw });
    auPlayer.load(frames);
    auPlayer.go(1e9);
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>people <select id="aun" onchange="auRun()"><option>3</option><option selected>5</option><option>7</option><option>10</option></select></label>
  <button onClick="auRun()">Other numbers</button>
  <div id="auplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF02186476">The Auction Algorithm: A Distributed Relaxation Method for the Assignment Problem</a> - Bertsekas (1988).</li>',
 '<li><a rel="external" href="https://doi.org/10.1287/inte.20.4.133">The Auction Algorithm for Assignment and Other Network Flow Problems: A Tutorial</a> - Bertsekas (1990).</li>',
]
page('auction-algorithm/index.html', "Bertsekas' Auction Algorithm", body, 'cores/auction-algorithm.js', demo_js, demo_html, 'auRun();', further)
