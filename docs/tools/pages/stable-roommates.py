import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Four students share two double rooms. A would like to live with B, B
with C, and C with A, and nobody wants D. Pair them any way you like:
whoever gets D can always talk one of the others into moving out.</p>
<p>This is the stable roommates problem. An even number of people each rank all the others, and they
must be paired so that no two people would both rather be with each
other than with their partners. In <a href="../gale-shapley/index.html">Gale-Shapley Stable Matching</a>, with two sides, such a matching always exists. With one
side it may not, as the four students show. Irving showed in 1985 how to find a stable
matching or prove there is none in $O(n^2)$ time. Kidney exchange
programmes, roommate and project-partner assignment, and peer-to-peer
networks pairing nodes face this one-sided version. I like it because a
second phase of "chasing second choices around a cycle" is all it takes
to settle what proposals alone cannot.</p>

<h3 id="phase-1-proposals">Phase 1: Proposals</h3>
<p>Everyone proposes to the first person on their list. A person who
receives a proposal holds the best one so far and rejects the rest, and
whenever someone holds a proposal from $p$, they strike from their list
everyone they like less than $p$, and are struck from those people's lists
too: no stable matching can pair them. Rejected people propose to the
next person still on their list. If anyone's list runs empty, there is no
stable matching. Otherwise phase 1 ends with every person holding a
proposal, and the reduced lists have a neat property: $q$ is first on
$p$'s list exactly when $p$ is last on $q$'s.</p>

<h3 id="phase-2-rotations">Phase 2: Rotations</h3>
<p>If every list now has one name, that is the stable matching. If some
list has two or more, find a <em>rotation</em>: start from such a person
$p_0$, let $q_0$ be the second name on $p_0$'s list and $p_1$ the last
name on $q_0$'s list, then $q_1$ the second on $p_1$'s, and so on until
the $p$'s repeat. Eliminating the rotation means each $q_i$ strikes
everyone after $p_i$: in effect each $p_i$ gives up its first choice and
moves to its second, which still leaves the lists consistent. Irving
proved that if a stable matching exists, some stable matching survives
every elimination, and if a list ever runs empty there is none. Each
elimination removes at least one name, so there are $O(n^2)$ of them in
total, and with care the whole algorithm is $O(n^2)$.</p>
<img src="img/lists.svg" alt="six preference lists A to F; grey crossed names were struck in phase 1, red crossed names were removed by one rotation in phase 2, and the boxed name left in each row is the stable partner: A with D, B with F, C with E" style="display: block; width: 70%; margin: 2em auto;"/>
<p>The tests compare Irving's answer with a brute-force search over every
perfect matching on $1500$ random instances of up to $10$ people: $108$ of
them had no stable matching, and Irving reported exactly those.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>stable_roommates(lists) {
  # phase 1
  while someone p is free {
    if p's list is empty: return none
    q <- first on p's list; q drops whoever it held (who becomes free) and holds p
    q strikes everyone after p (and is struck from their lists)
  }
  # phase 2
  while some list has two or more names {
    find a rotation p_0, q_0, p_1, q_1, ...: q_i = second(p_i), p_(i+1) = last(q_i)
    for each i: q_i strikes everyone after p_i
    if a list is empty: return none
  }
  return each person's one remaining name
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through Irving's algorithm on random preferences. Each row is a
person's list, best first; struck names are grey, the first remaining
name is bold. The last step shows the stable matching, or the reason
there is none.</p>
'''
demo_js = ESC + r'''

const SR_CODE = ['phase 1: propose; the receiver strikes worse names', 'phase 2: eliminate a rotation of second choices', 'one name left in every list: stable', 'a list is empty: no stable matching'];
let srPlayer = null, srPref = [];
const SR_N = 'ABCDEFGHIJ';
function srDraw(f) {
    const n = srPref.length, C = 36, H = 26;
    let svg = '<svg viewBox="0 0 ' + (60 + (n - 1) * C) + ' ' + (n * H + 14) + '" width="' + (60 + (n - 1) * C) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the preference lists">';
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
    const frames = [{ kind: 'start', lists: pref.map(l => l.slice()), note: pref.length + ' people with full preference lists', line: 0 }], name = s => s.replace(/\b(\d+)\b/g, (_, d) => SR_N[+d]);
    const res = stableRoommates(pref, st => frames.push({ ...st, note: name(st.note), line: { propose: 0, rotation: 1, done: 2, fail: 3 }[st.kind] }));
    const last = frames[frames.length - 1];
    if (res) last.note += ': ' + res.map((q, p) => p < q ? SR_N[p] + '-' + SR_N[q] : '').filter(Boolean).join(', ') + ' (blocking pairs: ' + blockingPairs(pref, res).length + ')';
    if (!srPlayer) srPlayer = new Player(document.getElementById('srplayer'), { code: SR_CODE, frames: [], draw: srDraw });
    srPlayer.load(frames);
    srPlayer.go(1e9);
}
function srRandom() { srRun(randomPreferences(+document.getElementById('srn').value)); }
function srNone() { srRun([[1, 2, 3], [2, 0, 3], [0, 1, 3], [0, 1, 2]]); }
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>people <select id="srn" onchange="srRandom()"><option>4</option><option selected>6</option><option>8</option><option>10</option></select></label>
  <button onClick="srRandom()">Random preferences</button>
  <button onClick="srNone()">An instance with no stable matching</button>
  <div id="srplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0196-6774(85)90033-1">An Efficient Algorithm for the "Stable Roommates" Problem</a> - Irving (1985).</li>',
 '<li><a rel="external" href="https://doi.org/10.1080/00029890.1962.11989827">College Admissions and the Stability of Marriage</a> - Gale and Shapley (1962), which posed the roommates problem.</li>',
]
page('stable-roommates/index.html', 'Stable Roommates by Irving', body, 'cores/stable-roommates.js', demo_js, demo_html, 'srRandom();', further)
