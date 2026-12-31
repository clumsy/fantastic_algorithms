import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Four friends go on holiday and get two rooms with two beds each. Who sleeps in which room? Everybody has somebody they would like best, and somebody they would rather not have.</p>
<p>You can't make everybody happy. But one thing mustn't happen. Two people in different rooms both say: "I would rather be with you than with the one I have." Then they swap in the night, and the whole plan is gone. A plan is good if <b>no two people want to run away together</b>.</p>
<p>If boys choose girls and girls choose boys, there is always such a plan. Here everybody can choose everybody, and then it may be that there isn't one at all. So the method has to notice that as well.</p>
<p>The same question comes up when pairs are made for a project, or when couples want to swap kidneys, because one of them would like to donate one to the other and it doesn't fit.</p>
<p>I like it because it goes as in real life. Everybody asks, is turned down, and asks the next one. And in the end there is one clever swap.</p>

<h3 id="phase-1-proposals">Everybody Asks</h3>
<p>Each of the four has written down whom they like best, second best and least:</p>
<table class="steps words">
<thead><tr><th></th><th>best</th><th>then</th><th>last</th></tr></thead>
<tbody>
<tr><td>Anna</td><td class="result">Ben</td><td>Clara</td><td>David</td></tr>
<tr><td>Ben</td><td>Clara</td><td class="result">Anna</td><td>David</td></tr>
<tr><td>Clara</td><td>Anna</td><td class="result">David</td><td>Ben</td></tr>
<tr><td>David</td><td class="result">Clara</td><td>Anna</td><td>Ben</td></tr>
</tbody>
</table>
<p>Now they ask one after the other, always the best one who hasn't turned them down yet. Whoever is asked says yes for the time being. But if somebody better comes, they let the old one go:</p>
<table class="steps words">
<thead><tr><th>who</th><th>asks</th><th>so</th></tr></thead>
<tbody>
<tr><td>Anna</td><td>Ben</td><td>yes for now</td></tr>
<tr><td>Ben</td><td>Clara</td><td>yes for now</td></tr>
<tr><td>Clara</td><td>Anna</td><td>yes for now</td></tr>
<tr><td>David</td><td>Clara</td><td>she likes David more, Ben is free again</td></tr>
<tr><td>Ben</td><td>Anna</td><td>she likes Ben more, Clara is free again</td></tr>
<tr><td>Clara</td><td>David</td><td>yes</td></tr>
</tbody>
</table>
<p>Anna shares with Ben, and Clara with David. Clara would have liked Anna better. But Anna doesn't want to leave Ben. So nobody runs away.</p>
<p>One more thing belongs to it. When Anna has been asked by Clara, she will never do worse than Clara. So she can <b>cross out everybody below her</b>, and they cross out Anna as well. In this way the lists get shorter and shorter.</p>

<h3 id="phase-2-rotations">When Everybody Has Said Yes and It Still Doesn't Fit</h3>
<p>Now with other wishes. Anna likes Ben best, Ben likes Clara, Clara likes David, and David likes Anna. Everybody asks, and everybody says yes for now. But Ben is with Clara, and Clara with David. That can't be.</p>
<p>So somebody has to give way. Start with somebody who still has a second name, and see what follows:</p>
<img src="img/ring.svg" alt="Anna, Ben, Clara and David at the corners of a square; two grey dashed arrows from Ben to Clara and from David to Anna are given up, and two orange ones from Ben to Anna and from David to Clara are new"/>
<ul>
<li>Ben lets Clara go and asks his second, that is Anna.</li>
<li>Anna likes Ben more than David. So David is free.</li>
<li>David asks his second, that is Clara.</li>
<li>And Clara has just been left by Ben. <b>The ring is closed.</b></li>
</ul>
<p>Now everybody has one name left: Anna and Ben, Clara and David. If Ben and David had kept their first wish, Anna and Clara would have run away together.</p>
<p>With more people there may be several such rings, one after the other. You go round each until everybody has only one name left. Robert Irving showed that you can't lose a good plan by that, if there is one.</p>

<h3 id="no-plan">When There Is No Plan</h3>
<p>Anna likes Ben best, Ben likes Clara, and Clara likes Anna. And nobody wants David. Whoever gets David will go to somebody who likes them best, and that one is glad to come. It is so with all three possible plans.</p>
<p>The method notices it. <b>David is turned down by everybody</b>, and his list is empty. As soon as that happens to anybody, there is no plan.</p>
<p>Is that rare? With four people it happens in 48 of all 1,296 possible cases. If you make up lists at random, there is no plan for ten people about one time in ten, and for fifty about one time in four.</p>
<p>And it is quick. With a hundred people there are 9,900 names on all the lists. In each step at least two of them are crossed out or somebody asks, and nobody asks the same person twice.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>The question is who may choose whom:</p>
<ul>
<li><b>Everybody can choose everybody, and nobody may want to run away.</b> Take this.</li>
<li><b>Two groups choose each other,</b> such as pupils and schools. Then take <a href="../gale-shapley/index.html">asking and being turned down</a>. There is always a plan.</li>
<li><b>There are no wishes, two people either fit or they don't.</b> Then look for <a href="../blossom/index.html">as many pairs as possible</a>.</li>
<li><b>Each pair has points, and the sum counts.</b> For two groups there is the <a href="../hungarian/index.html">Hungarian method</a>. But then two people may still want to run away.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Cross out on both sides.</b> If Anna crosses out David, David has to cross out Anna too. Otherwise he asks her later.</p>
<p><b>"No plan" isn't a mistake.</b> A program has to be able to say so, and somebody has to decide what happens then.</p>
<p><b>Nobody may be liked equally well.</b> With ties, no quick method is known. The same is true for rooms with three beds.</p>
<p><b>Nobody runs away, but not everybody is happy.</b> Somebody may well get the last one on their list.</p>
<p>Irving published it in 1985. In books it is called the stable roommates problem, and the rings are called rotations.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>share_rooms(lists) {
  # everybody asks
  while somebody has asked nobody or was let go {
    p <- that person
    if the list of p is empty: return "no plan"
    q <- the first name on the list of p
    q lets go of whoever was there and says yes to p
    q crosses out everybody after p, and they q
  }
  # the rings
  while somebody has two names or more {
    p[1] <- that person
    q[i] <- second name of p[i]
    p[i+1] <- last name of q[i]
    ... until somebody comes again: that is the ring
    for each p[i] in the ring:
      q[i] crosses out everybody after p[i]
    if a list is empty: return "no plan"
  }
  return the one name left on each list
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are Anna, Ben, Clara and David with their lists. Whoever is crossed out is grey, and whom you share with is blue at the end. Step back to see who asks whom. Then look at the ring, and at the four for whom there is no plan. How often does it go wrong with ten people?</p>
'''
demo_js = ESC + r'''

const SR_CODE = ['ask the best one left, and that one crosses out all below', 'go round a ring of second choices', 'everybody has one name left, and nobody runs away', 'somebody has no name left, so there is no plan'];
let srPlayer = null, srPref = [];
const SR_N = 'ABCDEFGHIJ';
function srDraw(f) {
    const n = srPref.length, C = 36, H = 26;
    let svg = '<svg viewBox="0 0 ' + (60 + (n - 1) * C) + ' ' + (n * H + 14) + '" width="' + (60 + (n - 1) * C) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the lists of wishes">';
    srPref.forEach((l, p) => {
        const y = 6 + p * H;
        svg += '<text x="20" y="' + (y + 17) + '" font-size="14" font-weight="bold">' + SR_N[p] + '</text>';
        l.forEach((q, k) => {
            const x = 50 + k * C, alive = f.lists[p].includes(q), first = alive && f.lists[p][0] === q, done = f.kind === 'done';
            if (first && (done || f.lists[p].length === 1)) svg += '<rect x="' + (x - 13) + '" y="' + (y + 2) + '" width="26" height="20" fill="#dde6ff" stroke="blue"/>';
            svg += '<text x="' + x + '" y="' + (y + 17) + '" text-anchor="middle" font-size="13"' + (alive ? (first ? ' font-weight="bold"' : '') : ' fill="gray" text-decoration="line-through" opacity="0.45"') + '>' + SR_N[q] + '</text>';
        });
    });
    return svg + '</svg>';
}
function srRun(pref) {
    srPref = pref;
    const frames = [{ kind: 'start', lists: pref.map(l => l.slice()), note: 'Everybody has put the others in order, the best one first.', line: 0 }], name = s => s.replace(/\b(\d+)\b/g, (_, d) => SR_N[+d]);
    const res = stableRoommates(pref, st => frames.push({ ...st, note: name(st.note) + '.', line: { propose: 0, rotation: 1, done: 2, fail: 3 }[st.kind] }));
    const last = frames[frames.length - 1];
    if (res) last.note += ' ' + res.map((q, p) => p < q ? SR_N[p] + ' and ' + SR_N[q] : '').filter(Boolean).join(', ') + ' share a room, and ' + (blockingPairs(pref, res).length ? 'some want' : 'nobody wants') + ' to run away.';
    if (!srPlayer) srPlayer = new Player(document.getElementById('srplayer'), { code: SR_CODE, frames: [], draw: srDraw });
    srPlayer.load(frames);
    srPlayer.go(1e9);
}
function srRandom() { srRun(randomPreferences(+document.getElementById('srn').value)); }
function srFour() { srRun([[1, 2, 3], [2, 0, 3], [0, 3, 1], [2, 0, 1]]); }
function srRing() { srRun([[1, 2, 3], [2, 0, 3], [3, 0, 1], [0, 1, 2]]); }
function srNone() { srRun([[1, 2, 3], [2, 0, 3], [0, 1, 3], [0, 1, 2]]); }
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>people <select id="srn" onchange="srRandom()"><option>4</option><option selected>6</option><option>8</option><option>10</option></select></label>
  <button onClick="srRandom()">Other wishes</button>
  <button onClick="srFour()">Anna, Ben, Clara, David</button>
  <button onClick="srRing()">A ring</button>
  <button onClick="srNone()">No plan</button>
  <div id="srplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0196-6774(85)90033-1">An Efficient Algorithm for the "Stable Roommates" Problem</a> - Irving (1985).</li>',
 '<li><a rel="external" href="https://doi.org/10.1080/00029890.1962.11989827">College Admissions and the Stability of Marriage</a> - Gale and Shapley (1962), which posed the roommates problem.</li>',
]
page('stable-roommates/index.html', 'Stable Roommates by Irving', body, 'cores/stable-roommates.js', demo_js, demo_html, 'srFour();', further)
