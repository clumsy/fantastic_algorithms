#!/usr/bin/env python3
"""Check the pages around the posts in headless Chrome, as one reader would use them: the index suggests a post, reading
it is noticed, the daily review asks its questions and brings them back, the reading paths show the way to a post and
what is known, the quiz asks and judges in both of its ways, and the questions of find.html lead to a post. In posts, a full stop
after a formula stays with it. The site is served on a free port of 127.0.0.1 meanwhile.
The logic itself (spacing, order, suggestions) is tested by tests/progress.js.
Usage: python3 tests/pages.py      CHROME=/path/to/chrome to override
"""
import functools
import http.server
import os
import shutil
import subprocess
import sys
import tempfile
import threading

DOCS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "docs")
CHROME = os.environ.get("CHROME") or next((c for c in (
    "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", shutil.which("google-chrome"), shutil.which("chromium"),
) if c and os.path.exists(c)), None)
if not CHROME:
    sys.exit("Chrome not found; set CHROME")

PAGE = r"""<!doctype html>
<iframe id="f" style="width: 1300px; height: 900px"></iframe>
<script>        // a mistake in the script below would otherwise only show as a test that never ends
addEventListener('error', e => fetch('/__result', { method: 'POST', body: 'FAIL the test script: ' + e.message + ', line ' + e.lineno }));
</script>
<script>
const R = [], f = document.getElementById('f'), wait = ms => new Promise(r => setTimeout(r, ms));
const check = (c, what) => R.push((c ? 'ok   ' : 'FAIL ') + what);
let w, d;
async function open(url) {
    await new Promise(r => { f.onload = r; f.src = url; });
    w = f.contentWindow; d = f.contentDocument;
    w.addEventListener('error', e => R.push('FAIL page error on ' + url + ': ' + e.message));
    w.confirm = () => true;
    await wait(400);
}
const $ = s => d.querySelector(s), $$ = s => [...d.querySelectorAll(s)], text = s => ($(s) || { textContent: '' }).textContent;
const saved = () => JSON.parse(localStorage.getItem('progress') || '{}');
const button = label => $$('button').find(b => b.textContent === label);

(async () => {
    localStorage.clear();
    // ---- a new reader
    await open('index.html');
    check(!$('#today').hidden && /^Read today: .+ on it\.$/.test(text('#today')) && $$('#today a').length === 1, 'the index suggests a post that others build on: ' + text('#today'));
    const today = text('#today');
    await open('index.html');
    check(text('#today') === today, 'the same one all day');
    await open('review.html');
    check(/haven't read a post yet/.test(text('#review')) && $('#review-data').hidden, 'the review has nothing to ask yet');
    button('Try five questions from any post').click(); await wait(50);
    check(/^1 of 5/.test(text('.card')) && !$('.answer'), 'but offers a try, with the answer hidden');
    for (let i = 0; i < 5; i++) { button('Show the answer').click(); button('I knew it').click(); }
    await wait(50);
    check(/just a taste|was a taste/.test(text('#review')) && localStorage.getItem('progress') === null, 'which saves nothing');

    // ---- reading a post
    await open('dijkstra/index.html');
    check(localStorage.getItem('progress') === null && $('.progress-line input') && !$('.progress-line input').checked, 'opening a post does not count as reading it');
    $('#recall').scrollIntoView(); await wait(400);
    check('dijkstra' in saved().seen, 'reaching its questions does');
    check(/Prim, Bellman-Ford and A\*/.test(text('.alike')), 'it names its look-alikes');

    // ---- the review
    await open('review.html');
    check(/^1 of 3 · Dijkstra's Algorithm/.test(text('.card')), 'the review asks its three questions');
    button('Show the answer').click();
    check($('.answer') && d.activeElement === button('I knew it'), 'the answer opens on a click, and the focus moves on');
    button('Not quite').click();
    check(/^2 of 3/.test(text('.card')) && saved().cards['dijkstra/0'][0] === 0, 'a missed question goes back to the start');
    for (let i = 0; i < 2; i++) { button('Show the answer').click(); button('I knew it').click(); }
    check(/Done for today\. The next question comes back tomorrow/.test(text('#review')) && !('dijkstra' in saved().known), 'done, and the missed one comes back tomorrow');
    let s = saved(); for (const k in s.cards) s.cards[k][1] -= 1; s.done[0] -= 1; localStorage.setItem('progress', JSON.stringify(s));      // a day later
    await open('index.html');
    check(/which you have read/.test(text('#today')) && /^10 questions/.test(text('#practice-left')), 'the next day the index suggests what builds on it');
    await open('review.html');
    button('Show the answer').click(); button('I knew it').click();
    check(/marked as known/.test(text('.news')) && 'dijkstra' in saved().known, 'once all are known, the post is marked as known');
    const copy = localStorage.getItem('progress');
    $('#forget-progress').click();
    check(localStorage.getItem('progress') === null && /haven't read a post yet/.test(text('#review')), 'everything can be forgotten');
    const load = async content => { const t = new w.DataTransfer(); t.items.add(new w.File([content], 'p.json')); $('#load-progress').files = t.files; $('#load-progress').dispatchEvent(new w.Event('change')); await wait(100); };
    await load('nonsense');
    check(/no progress in this file/.test(text('#review-message')) && localStorage.getItem('progress') === null, 'a wrong file is refused');
    await load(copy);
    check(localStorage.getItem('progress') === copy, 'and a saved copy brings everything back');

    // ---- the reading paths
    localStorage.clear();
    await open('reading-paths.html');
    const B = w.POSTS.before, alone = w.POSTS.order.find(s => !B[s] && !Object.values(B).some(l => l.includes(s)));
    const nodes = sel => $$(sel).map(n => n.dataset.post).sort().join();
    check(/Most paths begin with/.test(text('#my-map')) && text('.one-path h3') === 'A* Search' && nodes('.one-path .node') === 'a-star,bfs-dfs,binary-heap,dijkstra', 'the reading paths begin with an example, the way to one post');
    check($$('.reading-list input').length === w.POSTS.order.length && !$('.whole-map').open && $$('.whole-map .tick').length === $$('.whole-map .node').length, 'every post has a box in the lists, and the whole map is folded away');
    const tick = title => $$('.one-path .tick').find(t => t.getAttribute('aria-label') === 'I know ' + title);
    tick("Dijkstra's Algorithm").dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    check(nodes('.one-path .node.known') === 'bfs-dfs,binary-heap,dijkstra' && nodes('.whole-map .node.known') === nodes('.one-path .node.known') && tick("Dijkstra's Algorithm").getAttribute('aria-checked') === 'true', 'ticking a post also ticks what it builds on, in the lists and on the map too');
    check(nodes('.one-path .node.ready') === 'a-star' && !nodes('.whole-map .node.ready').split(',').includes('minimum-spanning-tree'), 'what is ready stands out, what needs more does not');
    button('Undo').click();
    check($$('.node.known, .node.ready, .reading-list .known').length === 0, 'and it can be undone');
    tick('A* Search').dispatchEvent(new w.KeyboardEvent('keydown', { key: ' ', bubbles: true }));
    $$('.reading-list li').find(l => l.querySelector('a').getAttribute('href') === '#' + alone).querySelector('input').click();
    check($$('.reading-list li.known').length === 5 && $('.one-path .progress-line input').checked && Object.keys(saved().known).length === 5, 'with the keyboard, and for posts that stand alone');
    const search = $('#path input');
    search.focus(); search.value = 'rsa'; search.dispatchEvent(new w.Event('input'));
    search.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'Enter', bubbles: true, cancelable: true })); await wait(80);
    check(w.location.hash === '#rsa' && text('.one-path h3') === 'RSA' && $$('.one-path .node').length === w.Progress.ancestors('rsa', B).length + 1 && d.activeElement === $('.one-path h3') && !search.value, 'typing a name chooses a post');
    const at = s => $('.one-path .node[data-post="' + s + '"]').closest('a');
    at('miller-rabin').dispatchEvent(new w.MouseEvent('mouseenter'));
    check(nodes('.one-path .node.near') === w.Progress.ancestors('miller-rabin', B).concat('rsa').sort().join(), 'hovering over a post highlights everything to read before it');
    at('miller-rabin').dispatchEvent(new w.MouseEvent('click', { bubbles: true, cancelable: true })); await wait(80);
    check(text('.one-path h3') === 'Miller-Rabin Primality Test' && at('miller-rabin').getAttribute('href') === 'miller-rabin/index.html', 'a click on it shows the way to it, and there it leads to the post');
    w.history.back(); await wait(80);
    check(text('.one-path h3') === 'RSA', 'and the back button returns');
    const tight = [];
    for (const width of ['1300px', '360px']) {       // real letters in a real browser: every tenth path
        f.style.width = width; await wait(80);
        const all = w.POSTS.order.filter(s => B[s]).filter((_, i) => i % 10 === 0).concat('gsw-homomorphic');
        for (const s of all) {
            w.location.hash = s; await wait(30);
            const map = $('.one-path .reading-map'), box = $('.one-path').getBoundingClientRect(), at = map.getBoundingClientRect();
            if (map.scrollWidth > map.clientWidth || at.left < box.left - 1 || at.right > box.right + 1) tight.push(s + ' is wider than ' + width);
            $$('.one-path .node').forEach(n => { if (n.querySelector('text').getBBox().width > n.querySelector('rect').getBBox().width - 4) tight.push(s + ': ' + n.dataset.post + ' at ' + width); });
        }
    }
    f.style.width = '1300px';
    check(!tight.length, 'the drawings and their titles fit, on a phone too ' + tight.slice(0, 4).join('; '));
    await open('a-star/index.html');
    check($('.reading-order a[href$="reading-paths.html#a-star"]'), 'a post links to its own path');
    await open('dijkstra/index.html');
    check($('.progress-line input').checked, 'the post shows the mark');
    $('.progress-line input').click();
    check(!('dijkstra' in saved().known) && 'a-star' in saved().known, 'and can take back its own');

    // ---- the quiz
    localStorage.clear();
    await open('quiz.html');
    // the question on the card without its maths, whose text MathJax replaces
    const bare = s => s.replace(/\$[^$]*\$/g, ' ').replace(/\s+/g, ' ').trim();
    const question = () => { const q = $('.asked').cloneNode(true); q.querySelectorAll('mjx-container').forEach(m => m.replaceWith(' ')); return bare(bare(q.textContent).replace(/^How do you /, '').replace(/\?$/, '')); };
    const about = () => { const q = question(); return Object.keys(w.USES).find(s => w.USES[s].some(u => bare(u[0]) === q)); };
    check($$('.options button').length === 4 && about(), 'the quiz asks: ' + text('.asked'));
    const maths = Object.keys(w.USES).flatMap(s => w.USES[s].map((u, i) => [s, i, u[0]])).filter(q => q[2].includes('$')), lost = [];
    for (const [s, i] of maths) { w.Quiz.ask($('.card'), s + '/' + i, { answered() {}, next() {} }); if (about() !== s) lost.push(s + '/' + i); }
    check(!lost.length, 'this test knows its questions, also the ' + maths.length + ' with maths ' + lost.slice(0, 3));
    await open('quiz.html');
    let right = about();
    $$('.options button').find(b => b.dataset.post === right).click(); await wait(50);
    check(/^✓ Yes, /.test(text('.verdict')) && $$('.options .right').length === 1 && $$('.options button').every(b => b.disabled) && /^1 of 1 right/.test(text('#quiz > .left')), 'the right one of four is accepted');
    button('Next').click();
    const missed = about(), asked = question();
    $$('.options button').find(b => b.dataset.post !== missed).click();
    check(/^✗ Not .+ here, but /.test(text('.verdict')) && $('.verdict a').getAttribute('href') === missed + '/index.html#where-to-use' && $$('.options .wrong').length === 1, 'a wrong one is shown with the right one and its post');
    button('Type the name').click(); await wait(60);
    const input = () => $('.finder-box input'), type = t => { input().value = t; input().dispatchEvent(new w.Event('input')); };
    const press = k => input().dispatchEvent(new w.KeyboardEvent('keydown', { key: k, bubbles: true, cancelable: true }));
    check(w.location.hash === '#type' && input() && !$('.options') && $('.finder-box ul').hidden && !$('.finder-box li'), 'typing offers nothing to choose from');
    input().focus(); type('t');
    check(!$('.finder-box ul').hidden && $$('.finder-box [role=option]').length === 8, 'until there is a letter');
    type('zzz');
    check(/No post has this name/.test(text('.finder-box')) && !$('.finder-box [role=option]'), 'and says when nothing fits');
    right = about(); type(w.POSTS.titles[right]); press('ArrowDown');
    check($('.finder-box [aria-selected=true]').textContent === w.POSTS.titles[right], 'the arrow keys choose');
    press('Enter');
    check(/^✓ Yes, /.test(text('.verdict')) && /^2 of 3 right/.test(text('#quiz > .left')), 'and Enter answers');
    let back = 0;
    while (back < 9 && question() !== asked) { back++; button('Next').click(); if (question() !== asked) button("I don't know").click(); }
    check(back > 1 && back <= 5, 'a missed question comes back after a few others');
    $('.quiz-top select').value = '#sampling'; $('.quiz-top select').dispatchEvent(new w.Event('change'));
    check(w.TOPICS[about()].includes('sampling') && text('#quiz > .left') === '', 'the topic can be chosen, and the count starts again');
    const kept = saved(), done = Object.values(kept.quiz), miss = Object.keys(kept.quiz).find(k => !kept.quiz[k][2]);
    check(done.length > 2 && /Right today: 2 of \d+\./.test(text('.board')) && $$('.board tr').length > 2, 'the scores are kept: ' + text('.board p'));
    for (const k in kept.quiz) kept.quiz[k][3] -= 1; kept.days = { [Object.keys(kept.days)[0] - 1]: Object.values(kept.days)[0] };      // a day later
    localStorage.setItem('progress', JSON.stringify(kept));
    await open('quiz.html');
    check(/Right today: 0 of 0\. In 7 days: 2 of \d+\./.test(text('.board')) && Object.keys(kept.quiz).some(k => !kept.quiz[k][2] && bare(w.USES[k.split('/')[0]][k.split('/')[1]][0]) === question()), 'they are there the next day, and what was missed is asked first');
    $('.quiz-top select').value = 'missed'; $('.quiz-top select').dispatchEvent(new w.Event('change'));
    check(kept.quiz[miss] && about() && !$('.quiz-top select').children[2].hidden, 'what was missed can be asked on its own');
    $('.board td button').click();
    check($('.quiz-top select').value === '#' + text('.board td button'), 'a click on a topic asks about it');
    await open('review.html');
    check(!$('#review-data').hidden && /Quiz questions known: 2 of \d+ asked/.test(text('#review-known')), 'and a copy can be saved with them');
    await open('quiz.html');
    button('Forget my scores').click();
    check(!Object.keys(saved().quiz).length && !text('.board'), 'the scores can be forgotten');

    // ---- today's practice
    localStorage.setItem('progress', JSON.stringify({ seen: { kmp: w.Progress.today() } }));
    await open('today.html');
    check(/^1 of 10 /.test(text('.card')) && !(saved().today || [0, 0])[1], 'the practice has ten questions');
    let kinds = {}, wrongs = 0;
    for (let i = 0; i < 10; i++) {
        if (button('Show the answer')) { kinds.recall = 1; button('Show the answer').click(); button('I knew it').click(); continue; }
        kinds.quiz = 1;
        const best = about();
        if (i === 9) { $('.card > .left a').click(); await wait(60); check(!!input() && /^10 of 10/.test(text('.card')), 'a name can be typed there too'); button("I don't know").click(); wrongs++; }
        else $$('.options button').find(b => b.dataset.post === best).click();
        button('Next').click();
    }
    await wait(30);
    check(kinds.recall && kinds.quiz && new RegExp('Done for today: ' + (10 - wrongs) + ' of 10 right').test(text('.card')) && /Now read: /.test(text('.card')), 'from the review and the quiz, and then a post to read');
    check(Object.keys(saved().quiz).length > 5 && Object.keys(saved().cards).length === 1 && saved().today[1] === 10, 'the answers count in both');
    await open('index.html');
    check(/Done for today, /.test(text('#practice-left')), 'the index knows that it is done');
    await open('today.html');
    check(/Done for today/.test(text('.card')) && !!button('Ten more'), 'so does the page, which offers more');
    button('Ten more').click();
    check(/^1 of 10 /.test(text('.card')), 'and has more');

    // ---- formulas: what follows one must not begin a line, and a bracket before one must not end it
    let ties = 0; const slipped = [];
    for (const post of ['burnside', 'josephus', 'pell-equation']) for (const width of ['375px', '1250px']) {
        f.style.width = width; await open(post + '/index.html');
        for (let k = 0; k < 100 && !$('mjx-container'); k++) await wait(100);
        await w.MathJax.startup.promise; await wait(200);
        $$('.tied').forEach(t => { ties++; const m = t.querySelector('mjx-container').getBoundingClientRect(), last = t.lastChild, g = d.createRange();
            if (last.nodeType !== 3 || !m.width) return;
            g.setStart(last, 0); g.setEnd(last, 1); const c = g.getBoundingClientRect();
            if (c.left < m.left && c.top > m.top + 8) slipped.push(post + ' ' + width + ': ' + t.textContent.slice(-20)); });
        $$('mjx-container:not([display="true"])').forEach(m => { const next = m.nextSibling; if (!m.closest('.tied') && next && next.nodeType === 3 && /^[.,;:?!)]/.test(next.data)) slipped.push(post + ': not tied, ' + next.data.slice(0, 12)); });
    }
    f.style.width = '1300px';
    check(ties > 100 && !slipped.length, 'a full stop stays with its formula, ' + ties + ' of them ' + slipped.slice(0, 3).join('; '));

    // ---- "ask me what comes next" in the step-by-step demos
    const demos = { kmp: 'kmpPlayer', 'largest-rectangle': 'lrPlayer', 'maximum-subarray': 'kdPlayer', 'monotonic-queue': 'mqPlayer', 'gale-shapley': 'gsPlayer', 'zero-one-bfs': 'zbPlayer', 'tarjan-scc': 'sccPlayer',
        'convex-hull': 'hullPlayer', 'z-algorithm': 'zPlayer', manacher: 'manPlayer', 'huffman-coding': 'hfPlayer', josephus: 'joPlayer', 'gray-code': 'gcPlayer' };
    localStorage.removeItem('guess');
    let questions = 0; const odd = [], fixed = [];
    for (const post in demos) {
        await open(post + '/index.html');
        const p = w.eval(demos[post]), n = p.frames().length, at = new Set(); let here = 0, most = 0;
        p.go(0); for (let i = 1; i < n; i++) p.forward();
        if (p.i !== n - 1 || p.asked) odd.push(post + ' asks though nobody wanted it');
        p.guess.click();
        if (!p.asked || p.askBox.hidden) odd.push(post + ' asks nothing when the box is ticked');
        for (let guard = 0; p.i < n - 1 && guard < 3 * n; guard++) {
            if (!p.asked && guard % 3) { const b = p.askBox.querySelector('button'); if (b && !/beginning/.test(b.textContent)) { b.click(); if (!p.asked) odd.push(post + ': the button asks nothing at ' + p.i); } }
            const from = p.i, k = p.asked || (p.forward(), p.asked);
            if (!k) { if (p.i !== from + 1) odd.push(post + ' is stuck at ' + from); continue; }
            here++; at.add(k.right); most = Math.max(most, k.a.length);
            const words = [k.q, k.why, ...k.a].join(' '), shown = p.askBox.querySelectorAll('button');
            if (p.i !== from || p.askBox.hidden || shown.length !== k.a.length || new Set(k.a).size !== k.a.length || !(k.right >= 0 && k.right < k.a.length) || /undefined|NaN|null|Infinity/.test(words)) odd.push(post + ' at ' + from + ': ' + words);
            const good = here % 2 === 0;             // every other guess is wrong, so that the questions go on
            shown[good ? k.right : (k.right + 1) % k.a.length].click();
            const said = p.note.textContent;
            if (p.i !== from + 1 || p.asked || said.startsWith('Right.') !== good || (!good && !said.startsWith('Not quite. The answer is “' + k.a[k.right] + '”.'))) odd.push(post + ' at ' + from + ' answers ' + said.slice(0, 60));
        }
        if (p.i !== n - 1 || here >= n) odd.push(post + ' ends at ' + p.i + ' of ' + (n - 1) + ' after ' + here + ' questions');
        const again = p.askBox.querySelector('button');
        if (!again || !/beginning/.test(again.textContent)) odd.push(post + ' offers no new start at the end');
        else { again.click(); if (!p.asked || p.score.all) odd.push(post + ' does not start anew'); }
        if (here < 2) odd.push(post + ' has ' + here + ' questions');
        if (here > 5 && at.size < 2) fixed.push(post);
        questions += here;
        p.guess.click();
    }
    check(!odd.length, Object.keys(demos).length + ' demos ask before a step, ' + questions + ' questions in all ' + odd.slice(0, 4).join('; '));
    check(!fixed.length, 'and the right answer is not always in the same place ' + fixed.join(', '));
    await open('gray-code/index.html');
    {
        const p = w.gcPlayer || w.eval('gcPlayer'), key = k => p.root.dispatchEvent(new w.KeyboardEvent('keydown', { key: k, bubbles: true }));
        p.go(0); p.guess.click(); let k = 0;
        while (k < 9) { if (!p.asked) key('ArrowRight'); if (!p.asked) break; key(String(p.asked.right + 1)); k++; }
        check(k === 3 && /won.t be asked again/.test(p.root.textContent) === false && p.i === 4, 'number keys answer, and after three right ones in a row it stops asking');
        await open('gray-code/index.html');
        check(w.eval('gcPlayer').guess.checked, 'the wish to guess is remembered');
        localStorage.removeItem('guess');
    }

    // ---- which algorithm?
    await open('find.html');
    const say = answers => { for (const a of answers) button(a === 'y' ? 'Yes' : 'No').click(); return wait(60); };
    for (const a of 'yynynnny') await say(a);
    check(/A\* Search/.test(text('#finder .answers')) && w.location.hash === '#yynynnny', 'eight answers lead to A*');
    $$('.trail a')[4].click(); await wait(60);
    check(w.location.hash === '#yyny' && /every place, or along every road/.test(text('#finder .asked')), 'an earlier question can be answered again');
    d.dispatchEvent(new w.KeyboardEvent('keydown', { key: 'y', bubbles: true })); await wait(60);
    check(w.location.hash === '#yynyy', 'Y and N answer too');
    const leaves = [], child = (e, sel) => [...e.children].find(c => c.matches(sel));
    (function walk(e, p) {                       // the endings of the tree, as the page lists them
        if (e.matches('.answers')) { leaves.push([p, [...e.querySelectorAll('a')].map(a => a.textContent).join()]); return; }
        for (const [k, side] of [['y', '.yes'], ['n', '.no']]) walk(child(child(e, side), '.ask, .answers'), p + k);
    })($('.whole-tree > .ask'), '');
    let wrong = 0, tried = 0;
    for (let i = 0; i < leaves.length; i += 3) {     // every third one: Chrome allows a page about 200 address changes in 10 s
        w.location.hash = leaves[i][0]; await wait(30); tried++;
        if ($$('#finder .answers a').map(a => a.textContent).join() !== leaves[i][1]) wrong++;
    }
    check(leaves.length === $$('.whole-tree .ask').length + 1 && leaves.every(l => l[1]) && !wrong, 'the questions end in ' + leaves.length + ' answers, and ' + tried + ' of them were reached');
})().catch(e => R.push('FAIL ' + e)).then(() => fetch('/__result', { method: 'POST', body: R.join('\n') }));
</script>
"""

result, done = [], threading.Event()


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path != "/__pages.html":
            return super().do_GET()
        body = PAGE.encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        result.append(self.rfile.read(int(self.headers["Content-Length"])).decode())
        self.send_response(204)
        self.end_headers()
        done.set()


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=DOCS))
threading.Thread(target=server.serve_forever, daemon=True).start()
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as profile:
    chrome = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--no-first-run", f"--user-data-dir={profile}", "--window-size=1400,1000",
                               f"http://127.0.0.1:{server.server_port}/__pages.html"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    done.wait(240)
    chrome.kill()
    chrome.wait()
out = result[0] if result else "FAIL no result within four minutes"
fails = sum(line.startswith("FAIL") for line in out.split("\n"))
print(out)
print(f"pages around the posts: {fails} failed")
sys.exit(1 if fails else 0)
