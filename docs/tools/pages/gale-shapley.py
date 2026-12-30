import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A young doctor is assigned to one hospital and would rather be at
another. That hospital would rather have her than the doctor it got. One
phone call, and the whole plan starts to fall apart. Can doctors and
hospitals be paired so that no such call is ever made?</p>
<p>They always can. Given $n$ proposers and $n$ acceptors, each ranking
all of the other side, the Gale-Shapley algorithm pairs them so that no proposer and acceptor would both rather
be with each other than with their partners. The residency match for
new doctors in the United States and New York City's high-school
admissions run on variants of it, and Shapley and Roth shared the 2012
economics Nobel prize for this line of work. I'm fond of it because a
stable matching always exists, and the proof is the algorithm.</p>

<h3 id="proposals">Proposals</h3>
<p>While some proposer is unmatched, it proposes to the best acceptor
on its list it has not tried yet. The acceptor keeps whichever of its
current partner and the new proposer it ranks higher, and rejects the
other, who becomes free again. Here are three of each:</p>
<img src="img/rounds.svg" alt="preference lists and six proposals ending in the matching A with x, B with y, C with z" style="display: block; width: 90%; margin: 2em auto;"/>
<p>x is courted three times and trades up twice, from B to C to A.
Acceptors only ever trade up, and proposers only move down their
lists, so after at most $n^2$ proposals everyone is matched.</p>

<h3 id="why-it-is-stable">Why It Is Stable</h3>
<p>Suppose proposer $p$ and acceptor $a$ prefer each other to their
final partners. Then $p$ proposed to $a$ before reaching its final
partner, and $a$ rejected $p$, at that moment or later, for someone it
liked better. Since acceptors only trade up, $a$'s final partner is
better than $p$ in $a$'s eyes, a contradiction. So no such pair
exists.</p>
<p>More surprisingly, the outcome does not depend on the order of the
proposals, and it is the best stable matching for every proposer at
once and the worst for every acceptor. Which side proposes matters:
the residency match had hospitals proposing until 1997, when it was
redesigned so that applicants propose. With $1{,}000$ of each and random lists, the demo's
code made $7{,}530$ proposals, close to $n \ln n \approx 6{,}908$, and
proposers got, on average, their $7.5$-th choice.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>gale_shapley(prop_prefs, acc_prefs) {
  all proposers are free
  while some proposer p is free {
    let a = the best acceptor p has not proposed to
    if a is free then match(p, a)
    else if a prefers p to its partner q { match(p, a); free(q) }
    # otherwise a rejects p, who stays free
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can draw random preferences for $n$ of each and see how
well each side does, depending on who proposes. For up to $8$ of each,
the player steps through the proposals: held offers are blue lines, the
current proposal is green if accepted and red if rejected, and each
proposer's list marks the choices already tried.</p>
'''
demo_js = ESC + r'''

const GS_CODE = ['p <- a free proposer; a <- the best acceptor p has not tried', '  if a is free: hold p', '  else if a prefers p to its partner q: hold p, free q', '  else: a rejects p'];
let gsPlayer = null;
function gsDrawStep(f) {
    const { A, B } = gsPlayer, n = A.length, L = i => String.fromCharCode(65 + i), l = i => String.fromCharCode(97 + i), DY = 40, H = 30 + n * DY;
    const xp = 150, xa = 330;
    let svg = '<svg viewBox="0 0 560 ' + H + '" width="560" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    const y = i => 24 + i * DY;
    f.partner.forEach((p, a) => { if (p >= 0) svg += '<line x1="' + xp + '" y1="' + y(p) + '" x2="' + xa + '" y2="' + y(a) + '" stroke="blue" stroke-width="2"/>'; });
    if (f.line > 0) { const ok = f.result === 'accept'; svg += '<line x1="' + xp + '" y1="' + y(f.p) + '" x2="' + xa + '" y2="' + y(f.a) + '" stroke="' + (ok ? 'darkgreen' : 'red') + '" stroke-width="3" stroke-dasharray="' + (ok ? '' : '6 4') + '"/>'; }
    else svg += '<line x1="' + xp + '" y1="' + y(f.p) + '" x2="' + xa + '" y2="' + y(f.a) + '" stroke="gray" stroke-width="2" stroke-dasharray="3 3"/>';
    for (let i = 0; i < n; i++) {
        const prefs = A[i].map((a, k) => '<tspan fill="' + (k < f.next[i] ? 'gray' : 'black') + '"' + (k === f.next[i] - 1 && i === f.p ? ' font-weight="bold"' : '') + '>' + l(a) + '</tspan>').join(' ');
        svg += '<text x="' + (xp - 22) + '" y="' + (y(i) + 5) + '" text-anchor="end" font-size="13" font-family="monospace">' + prefs + '</text>';
        svg += '<circle cx="' + xp + '" cy="' + y(i) + '" r="13" fill="white" stroke="' + (i === f.p ? 'red' : 'black') + '" stroke-width="' + (i === f.p ? 2.5 : 1) + '"/><text x="' + xp + '" y="' + (y(i) + 5) + '" text-anchor="middle" font-size="14" fill="black">' + L(i) + '</text>';
        svg += '<circle cx="' + xa + '" cy="' + y(i) + '" r="13" fill="white" stroke="' + (i === f.a ? 'red' : 'black') + '" stroke-width="' + (i === f.a ? 2.5 : 1) + '"/><text x="' + xa + '" y="' + (y(i) + 5) + '" text-anchor="middle" font-size="14" fill="black">' + l(i) + '</text>';
        svg += '<text x="' + (xa + 22) + '" y="' + (y(i) + 5) + '" font-size="13" font-family="monospace" fill="black">' + B[i].map(L).join(' ') + '</text>';
    }
    return svg + '</svg>';
}
function gsNote(f) {
    const L = i => String.fromCharCode(65 + i), l = i => String.fromCharCode(97 + i);
    if (f.line === 0) return L(f.p) + ' proposes to ' + l(f.a) + ', its choice #' + f.next[f.p] + '.';
    if (f.line === 1) return l(f.a) + ' was free and holds ' + L(f.p) + '.';
    if (f.line === 2) return l(f.a) + ' prefers ' + L(f.p) + ' to ' + L(f.dropped) + ': it trades up, and ' + L(f.dropped) + ' is free again.';
    return l(f.a) + ' prefers its partner ' + L(f.partner[f.a]) + ' and rejects ' + L(f.p) + '.';
}


// the question before a step (player.js)
function gsAsk(f, g) {
    const q = f.partner[f.a], L = i => String.fromCharCode(65 + i), a = String.fromCharCode(97 + f.a);
    if (f.line !== 0 || q < 0) return null;
    return { q: a + ' is with ' + L(q) + ', and now ' + L(f.p) + ' proposes. What does ' + a + ' do?', a: ['stay with ' + L(q), 'change to ' + L(f.p)], right: g.line === 3 ? 0 : 1,
        why: 'In ' + a + '’s list on the right, ' + (g.line === 3 ? L(q) + ' comes before ' + L(f.p) : L(f.p) + ' comes before ' + L(q)) + '.' };
}

function gsRun() {
    const n = Math.max(2, Math.min(2000, parseInt(document.getElementById('gsn').value, 10) || 8));
    const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    const A = Array.from({ length: n }, () => shuffle([...Array(n).keys()])), B = Array.from({ length: n }, () => shuffle([...Array(n).keys()]));
    const sa = { proposals: 0 }, sb = { proposals: 0 };
    const mA = galeShapley(A, B, sa), mB = galeShapley(B, A, sb);
    const avg = (m, P, Q) => { const inv = new Int32Array(n); m.forEach((a, p) => inv[a] = p); return [m.reduce((s, a, p) => s + P[p].indexOf(a) + 1, 0) / n, inv.reduce((s, p, a) => s + Q[a].indexOf(p) + 1, 0) / n]; };
    const [a1, b1] = avg(mA, A, B), [b2, a2] = avg(mB, B, A);
    let table = '';
    if (n <= 8) {
        if (!gsPlayer) gsPlayer = new Player(document.getElementById('gsplayer'), { code: GS_CODE, frames: [], draw: gsDrawStep, ask: gsAsk });
        gsPlayer.A = A; gsPlayer.B = B;                          // read by gsDrawStep
        const fr = galeShapleySteps(A, B); fr.forEach(f => f.note = gsNote(f));
        gsPlayer.load(fr);
        document.getElementById('gsplayer').style.display = '';
        const L = i => String.fromCharCode(65 + i), l = i => String.fromCharCode(97 + i);
        table = '<table class="trace"><tr><th>proposer</th><th>preferences</th><th></th><th>acceptor</th><th>preferences</th></tr>' + A.map((p, i) => '<tr><td>' + L(i) + '</td><td style="font-family: monospace;">' + p.map(l).join(' ') + '</td><td></td><td>' + l(i) + '</td><td style="font-family: monospace;">' + B[i].map(L).join(' ') + '</td></tr>').join('') + '</table>' +
            '<p>Capitals propose: ' + mA.map((a, p) => L(p) + '–' + l(a)).join(', ') + '. Lower case propose: ' + mB.map((a, p) => L(a) + '–' + l(p)).sort().join(', ') + '.</p>';
    }
    if (n > 8 && gsPlayer) document.getElementById('gsplayer').style.display = 'none';
    document.getElementById('gsout').innerHTML = table + '<table class="trace"><tr><th>who proposes</th><th>proposals</th><th>proposers get choice #</th><th>acceptors get choice #</th></tr>' +
        '<tr><td>side 1 (capitals)</td><td>' + sa.proposals + '</td><td>' + a1.toFixed(2) + '</td><td>' + b1.toFixed(2) + '</td></tr>' +
        '<tr><td>side 2 (lower case)</td><td>' + sb.proposals + '</td><td>' + b2.toFixed(2) + '</td><td>' + a2.toFixed(2) + '</td></tr></table>' +
        '<p>Average rank of the partner each side ends up with, 1 being first choice, over ' + n + ' of each.</p>';
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>n <input type="number" id="gsn" value="6" min="2" max="2000" style="width: 6em;" /></label>
  <button onClick="gsRun()">Random preferences</button>
  <div id="gsplayer"></div>
  <div id="gsout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1080/00029890.1962.11989827">College Admissions and the Stability of Marriage</a> - Gale and Shapley (1962), the original paper.</li>',
 '<li><a rel="external" href="https://www.nobelprize.org/prizes/economic-sciences/2012/popular-information/">Stable matching: theory, evidence, and practical design</a> - the Nobel committee\'s popular summary of the 2012 prize to Roth and Shapley.</li>',
]
page('gale-shapley/index.html', 'Gale-Shapley Stable Matching', body, 'cores/gale-shapley.js', demo_js, demo_html, 'gsRun();', further)
