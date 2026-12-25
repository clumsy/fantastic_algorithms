#!/usr/bin/env python3
"""Check the pages around the posts in headless Chrome, as one reader would use them: the index suggests a post, reading
it is noticed, the daily review asks its questions and brings them back, the reading paths show what is known and what
comes next, the quiz asks and judges in both of its ways, and the questions of find.html lead to a post. The site is served on a free port of 127.0.0.1 meanwhile.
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
    check(/Most paths begin with/.test(text('#my-map')) && $$('.tick').length + $$('.reading-alone input').length === w.POSTS.order.length, 'every post on the reading paths has a box');
    const tick = title => $$('.tick').find(t => t.getAttribute('aria-label') === 'I know ' + title);
    tick("Dijkstra's Algorithm").dispatchEvent(new w.MouseEvent('click', { bubbles: true }));
    check($$('.node.known').map(n => n.id).sort().join() === 'bfs-dfs,binary-heap,dijkstra' && tick("Dijkstra's Algorithm").getAttribute('aria-checked') === 'true', 'ticking a post also ticks what it builds on');
    check($$('.node.ready').some(n => n.id === 'a-star') && !$$('.node.ready').some(n => n.id === 'minimum-spanning-tree'), 'what is ready stands out, what needs more does not');
    button('Undo').click();
    check($$('.node.known, .node.ready').length === 0, 'and it can be undone');
    tick('A* Search').dispatchEvent(new w.KeyboardEvent('keydown', { key: ' ', bubbles: true }));
    $('.reading-alone input').click();
    check($$('.node.known').length === 4 && $('.reading-alone li').classList.contains('known') && Object.keys(saved().known).length === 5, 'with the keyboard, and for posts that stand alone');
    await open('dijkstra/index.html');
    check($('.progress-line input').checked, 'the post shows the mark');
    $('.progress-line input').click();
    check(!('dijkstra' in saved().known) && 'a-star' in saved().known, 'and can take back its own');

    // ---- the quiz
    localStorage.clear();
    await open('quiz.html');
    const about = () => { const q = text('.asked').replace(/^How do you /, '').replace(/\?$/, ''); return Object.keys(w.USES).find(s => w.USES[s].some(u => u[0] === q)); };
    check($$('.options button').length === 4 && about(), 'the quiz asks: ' + text('.asked'));
    let right = about();
    $$('.options button').find(b => b.dataset.post === right).click(); await wait(50);
    check(/^✓ Yes, /.test(text('.verdict')) && $$('.options .right').length === 1 && $$('.options button').every(b => b.disabled) && /^1 of 1 right/.test(text('#quiz > .left')), 'the right one of four is accepted');
    button('Next').click();
    const missed = about(), asked = text('.asked');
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
    while (back < 9 && text('.asked') !== asked) { back++; button('Next').click(); if (text('.asked') !== asked) button("I don't know").click(); }
    check(back > 1 && back <= 5, 'a missed question comes back after a few others');
    $('.quiz-top select').value = '#sampling'; $('.quiz-top select').dispatchEvent(new w.Event('change'));
    check(w.TOPICS[about()].includes('sampling') && text('#quiz > .left') === '', 'the topic can be chosen, and the count starts again');
    const kept = saved(), done = Object.values(kept.quiz), miss = Object.keys(kept.quiz).find(k => !kept.quiz[k][2]);
    check(done.length > 2 && /Right today: 2 of \d+\./.test(text('.board')) && $$('.board tr').length > 2, 'the scores are kept: ' + text('.board p'));
    for (const k in kept.quiz) kept.quiz[k][3] -= 1; kept.days = { [Object.keys(kept.days)[0] - 1]: Object.values(kept.days)[0] };      // a day later
    localStorage.setItem('progress', JSON.stringify(kept));
    await open('quiz.html');
    check(/Right today: 0 of 0\. In 7 days: 2 of \d+\./.test(text('.board')) && Object.keys(kept.quiz).some(k => !kept.quiz[k][2] && w.USES[k.split('/')[0]][k.split('/')[1]][0] === text('.asked').slice(11, -1)), 'they are there the next day, and what was missed is asked first');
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
    done.wait(120)
    chrome.kill()
    chrome.wait()
out = result[0] if result else "FAIL no result within two minutes"
fails = sum(line.startswith("FAIL") for line in out.split("\n"))
print(out)
print(f"pages around the posts: {fails} failed")
sys.exit(1 if fails else 0)
