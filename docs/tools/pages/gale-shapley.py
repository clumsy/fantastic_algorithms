import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Cleo has just become a doctor and gets a place at the Hill hospital. But she would rather work at the City hospital. And the City hospital would rather have Cleo than the doctor it got. One phone call, and the whole plan falls apart.</p>
<p>That is what really happened in the 1940s. Hospitals called students earlier and earlier, in the end two years before they had finished. Everybody was afraid that somebody else would be quicker.</p>
<p>Can you give out the places so that nobody wants to make such a call? You can, always, whatever the wishes are. And finding such a plan is no harder than a conversation at a dance.</p>
<p>Today young doctors in the United States are given out in this way, and pupils in New York get their schools with it.</p>
<p>I like it because there is no doubt that a good plan exists. You just carry on, and at the end you hold it in your hands.</p>

<h3 id="proposals">Three Doctors</h3>
<p>Ann, Bob and Cleo each write down which hospital they like best, second and third. The hospitals write down their list of doctors as well:</p>
<table class="steps words">
<thead><tr><th>doctor</th><th>wants</th><th>hospital</th><th>wants</th></tr></thead>
<tbody>
<tr><td>Ann</td><td>Lake, City, Hill</td><td>City</td><td>Ann, Cleo, Bob</td></tr>
<tr><td>Bob</td><td>City, Lake, Hill</td><td>Lake</td><td>Bob, Ann, Cleo</td></tr>
<tr><td>Cleo</td><td>City, Hill, Lake</td><td>Hill</td><td>Ann, Bob, Cleo</td></tr>
</tbody>
</table>
<p>Now the doctors ask, one after the other, and begin with their first choice. A hospital never says "yes" at once. It says "perhaps", and keeps the best one who has asked so far:</p>
<table class="steps words">
<thead><tr><th></th><th>asks</th><th>the hospital</th><th>free again</th></tr></thead>
<tbody>
<tr><td>1</td><td>Ann asks Lake</td><td>perhaps</td><td></td></tr>
<tr><td>2</td><td>Bob asks City</td><td>perhaps</td><td></td></tr>
<tr><td>3</td><td>Cleo asks City</td><td>likes her better than Bob</td><td>Bob</td></tr>
<tr><td>4</td><td>Bob asks Lake</td><td>likes him better than Ann</td><td>Ann</td></tr>
<tr><td>5</td><td>Ann asks City</td><td>likes her better than Cleo</td><td>Cleo</td></tr>
<tr><td>6</td><td>Cleo asks Hill</td><td class="result">perhaps</td><td></td></tr>
</tbody>
</table>
<p>Nobody is free any more, so every "perhaps" becomes a "yes". Ann goes to City, Bob to Lake and Cleo to Hill:</p>
<img src="img/rounds.svg" alt="three doctors on the left and three hospitals on the right; six numbered lines show who asked whom; the three that count in the end, Ann to City, Bob to Lake and Cleo to Hill, are thick and blue"/>
<p>City got better and better, from Bob to Cleo to Ann. And the doctors went further and further down their lists. That is why it has to come to an end.</p>

<h3 id="why-it-is-stable">Why Nobody Picks up the Phone</h3>
<p>Cleo would rather be at City. Should she call? City has turned her down, because Ann had asked. Since then it could only have got somebody better still. So it won't change its mind. The call is of no use.</p>
<p>It is the same for everybody. <b>If you would rather be somewhere else, you have already asked there,</b> because it stands higher on your list. And you were turned down for somebody they like better.</p>
<p>You may think that the result depends on who asks first. It doesn't. Whoever begins, and whoever is next, the same pairs always come out. Try it with paper and pencil.</p>

<h3 id="who-asks">It Matters Who Asks</h3>
<p>Take two doctors and two hospitals. Ann wants North most and Bob South. But North wants Bob most, and South wants Ann.</p>
<table class="steps words">
<thead><tr><th></th><th>result</th><th>who is happy</th></tr></thead>
<tbody>
<tr><td>the doctors ask</td><td>Ann to North, Bob to South</td><td class="result">the doctors</td></tr>
<tr><td>the hospitals ask</td><td>Bob to North, Ann to South</td><td class="result">the hospitals</td></tr>
</tbody>
</table>
<p>Both plans hold, and nobody picks up the phone. But they aren't equally good for everybody. <b>Whoever asks gets the best partner that is possible in any such plan.</b> Whoever is asked gets the worst.</p>
<p>In America the hospitals asked until 1997. Then the doctors noticed, and since then it is the other way round.</p>
<p>With a thousand on each side and random wishes, about $7{,}500$ questions are needed. Those who ask get their seventh or eighth choice on average.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Many things are about pairs, and they are easily mixed up:</p>
<ul>
<li><b>Two sides, both have wishes, and nobody should run away.</b> Take this.</li>
<li><b>Only one side has wishes, and things already belong to somebody.</b> See <a href="../top-trading-cycles/index.html">the six rooms</a>.</li>
<li><b>There are no two sides.</b> Four students share two rooms, for example. Then such a plan doesn't always exist. See <a href="../stable-roommates/index.html">the room-mates</a>.</li>
<li><b>It should cost as little as possible altogether.</b> Then wishes don't count, only numbers. See <a href="../hungarian/index.html">four friends and four jobs</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Nobody runs away, but that doesn't mean all are happy.</b> In our example Cleo got her second choice. Other examples are worse.</p>
<p><b>Those who are asked can lie.</b> For those who ask it never pays. But a hospital can sometimes get somebody better by pretending not to want certain people.</p>
<p><b>Several places.</b> A hospital with five places keeps the best five who have asked so far. Otherwise everything stays the same.</p>
<p><b>Couples.</b> If two doctors want to work in the same town, it may happen that no plan holds at all. In practice programs try and are usually lucky.</p>
<p>David Gale and Lloyd Shapley wrote it down in 1962. It turned out that the hospitals had been using almost the same method since 1952. In 2012 Shapley and Alvin Roth got the Nobel Prize in economics for this and what came of it. In books such a plan is a stable matching.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>pair_up(doctors, hospitals) {
  all doctors are free
  while a doctor d is free
    and still has someone on the list {
      h <- the best hospital d hasn't asked yet
      if h has nobody:
        h keeps d
      else if h likes d better than its doctor e {
        h keeps d
        e is free again
      }
      # else: d stays free and asks the next one
  }
  every "perhaps" becomes a "yes"
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Capital letters are doctors and small ones hospitals. Their lists stand beside them, and what has been asked already is grey. Go through it question by question. The table at the end compares what happens if the doctors ask with what happens if the hospitals do. Then take a thousand of each.</p>
'''
demo_js = ESC + r'''

const GS_CODE = ['a free doctor asks the best hospital not asked yet', '  it has nobody: perhaps', '  it likes this one better: perhaps, and the other is free', '  it likes its own better: no'];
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
    if (f.line === 0) return L(f.p) + ' asks ' + l(f.a) + ', number ' + f.next[f.p] + ' on the list.';
    if (f.line === 1) return l(f.a) + ' has nobody, so it says perhaps.';
    if (f.line === 2) return l(f.a) + ' likes ' + L(f.p) + ' better than ' + L(f.dropped) + ', so ' + L(f.dropped) + ' is free again.';
    return l(f.a) + ' likes ' + L(f.partner[f.a]) + ' better and says no to ' + L(f.p) + '.';
}


// the question before a step (player.js)
function gsAsk(f, g) {
    const q = f.partner[f.a], L = i => String.fromCharCode(65 + i), a = String.fromCharCode(97 + f.a);
    if (f.line !== 0 || q < 0) return null;
    return { q: a + ' has ' + L(q) + ', and now ' + L(f.p) + ' asks. What does ' + a + ' do?', a: ['stay with ' + L(q), 'change to ' + L(f.p)], right: g.line === 3 ? 0 : 1,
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
        table = '<table class="trace"><tr><th>doctor</th><th>wants</th><th></th><th>hospital</th><th>wants</th></tr>' + A.map((p, i) => '<tr><td>' + L(i) + '</td><td style="font-family: monospace;">' + p.map(l).join(' ') + '</td><td></td><td>' + l(i) + '</td><td style="font-family: monospace;">' + B[i].map(L).join(' ') + '</td></tr>').join('') + '</table>' +
            '<p>If the doctors ask: ' + mA.map((a, p) => L(p) + '–' + l(a)).join(', ') + '. If the hospitals ask: ' + mB.map((a, p) => L(a) + '–' + l(p)).sort().join(', ') + '.</p>';
    }
    if (n > 8 && gsPlayer) document.getElementById('gsplayer').style.display = 'none';
    document.getElementById('gsout').innerHTML = table + '<table class="trace"><tr><th>who asks</th><th>questions</th><th>those who ask get their choice</th><th>the others get their choice</th></tr>' +
        '<tr><td>the doctors</td><td>' + sa.proposals + '</td><td>' + a1.toFixed(2) + '</td><td>' + b1.toFixed(2) + '</td></tr>' +
        '<tr><td>the hospitals</td><td>' + sb.proposals + '</td><td>' + b2.toFixed(2) + '</td><td>' + a2.toFixed(2) + '</td></tr></table>' +
        '<p>That is the average over ' + n + ' of each, and 1 would be the first choice for all.</p>';
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>how many of each <input type="number" id="gsn" value="6" min="2" max="2000" style="width: 6em;" /></label>
  <button onClick="gsRun()">Other wishes</button>
  <div id="gsplayer"></div>
  <div id="gsout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1080/00029890.1962.11989827">College Admissions and the Stability of Marriage</a> - Gale and Shapley (1962), the original paper.</li>',
 '<li><a rel="external" href="https://www.nobelprize.org/prizes/economic-sciences/2012/popular-information/">Stable matching: theory, evidence, and practical design</a> - the Nobel committee\'s popular summary of the 2012 prize to Roth and Shapley.</li>',
]
page('gale-shapley/index.html', 'Gale-Shapley Stable Matching', body, 'cores/gale-shapley.js', demo_js, demo_html, 'gsRun();', further)
