#!/usr/bin/env python3
"""Check that the posts fit a phone, in headless Chrome: at 360 px no page scrolls sideways, no displayed formula is cut
off (it would have to be scrolled), and no formula in the text sticks out of its column.
The site is served on a free port of 127.0.0.1 meanwhile. Formulas are measured with MathJax's own fonts, so this needs the network.
Usage: python3 tests/phone.py [post ...]      CHROME=/path/to/chrome to override, WIDTH=375 for another phone,
FONT="Iowan Old Style" for the font of iPhones; it is Charis SIL otherwise, the web font that all other phones get
"""
import functools
import http.server
import json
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
WIDTH = int(os.environ.get("WIDTH", "360"))
FONT = os.environ.get("FONT", "Charis SIL")
posts = sys.argv[1:] or sorted(p for p in os.listdir(DOCS) if p != "tools" and os.path.exists(os.path.join(DOCS, p, "index.html")))

PAGE = r"""<!doctype html>
<body></body>
<script>
const posts = POSTS, WIDTH = WIDTH_PX, FONT = FONT_NAME, wait = ms => new Promise(r => setTimeout(r, ms)), short = s => s.replace(/\s+/g, ' ').trim();
const post = body => fetch('/__result', { method: 'POST', body: JSON.stringify(body) });

async function open(f, name) {
    await new Promise(r => { f.onload = r; f.src = '/' + name + '/index.html'; });
    const w = f.contentWindow, d = f.contentDocument;
    d.documentElement.style.setProperty('--font', '"' + FONT + '", serif');
    if (d.querySelector('script[src*="mathjax.js"]')) {
        for (let k = 0; k < 200 && !(w.MathJax && w.MathJax.startup && w.MathJax.startup.promise); k++) await wait(50);
        await w.MathJax.startup.promise;
        await d.fonts.ready; await wait(120); await d.fonts.ready;
    }
    let r;                                              // mathjax.js folds long formulas a moment after they are drawn
    for (let k = 0; k < 4; k++) { r = measure(w, d, name); if (!r.page && !r.display.length && !r.inline.length) break; await wait(400); }
    return r;
}

function measure(w, d, name) {
    const out = { post: name, page: 0, display: [], inline: [], other: [] };
    const article = d.querySelector('article') || d.body, right = article.getBoundingClientRect().right, screen = d.documentElement.clientWidth;
    out.page = d.documentElement.scrollWidth - screen;
    for (const m of w.MathJax && w.MathJax.startup.document ? Array.from(w.MathJax.startup.document.math) : []) {
        const e = m.typesetRoot;
        if (!e || !e.isConnected || !e.getClientRects().length) continue;
        if (m.display) {
            const over = e.scrollWidth - e.clientWidth;
            if (over > 1) out.display.push([over, short(m.math)]);
        } else {
            const over = Math.round(e.getBoundingClientRect().right - right);
            if (over > 2 && !e.closest('table, .demo, #demo')) out.inline.push([over, short(m.math)]);
            const next = e.nextSibling, end = [...e.querySelectorAll('.piece')].pop();         // folded: is the comma after it still on its last line?
            if (end && next && next.nodeType === 3 && /^[^\s]/.test(next.data)) {
                const g = d.createRange(); g.setStart(next, 0); g.setEnd(next, 1);
                if (g.getBoundingClientRect().left < end.getBoundingClientRect().right - 2) out.inline.push([0, 'what follows begins a new line after ' + short(m.math)]);
            }
        }
    }
    for (const e of d.querySelectorAll('.break-it code')) {            // hidden ones have no width
        const over = Math.round(e.getBoundingClientRect().right - right);
        if (over > 1) out.inline.push([over, 'the line of the switch, ' + short(e.textContent)]);
    }
    if (out.page > 0) for (const e of article.querySelectorAll('*')) {     // what is wider than the screen, unless it scrolls by itself
        const r = e.getBoundingClientRect();
        const word = e.children.length < 4 && e.scrollWidth > e.clientWidth + 1 && w.getComputedStyle(e).display === 'block' ? r.left + e.scrollWidth : 0;     // a word that can't break
        if (Math.max(r.right, word) <= screen + 0.5 || !r.width || e.closest('mjx-container')) continue;
        let p = e.parentElement; while (p && p !== d.body && w.getComputedStyle(p).overflowX === 'visible') p = p.parentElement;
        if (p && p !== d.body) continue;
        if ([...e.children].some(c => c.getBoundingClientRect().right > screen + 0.5 && c.nodeName !== 'MJX-CONTAINER')) continue;
        out.other.push([Math.round(Math.max(r.right, word) - screen), e.nodeName.toLowerCase() + (e.id ? '#' + e.id : '') + (e.className && e.className.baseVal === undefined ? '.' + e.className : '') + ' ' + short(e.textContent).slice(0, 50)]);
    }
    return out;
}

const todo = posts.slice();
Promise.all([0, 1, 2].map(async () => {
    const f = document.createElement('iframe'); f.style.cssText = 'height: 700px; border: 0; width: ' + WIDTH + 'px'; document.body.append(f);
    while (todo.length) { const name = todo.shift(); let r; try { r = await open(f, name); } catch (e) { r = { post: name, error: String(e) }; } await post(r); }
})).then(() => post({ end: true }));
</script>
""".replace("WIDTH_PX", str(WIDTH)).replace("FONT_NAME", json.dumps(FONT))

results, done, heard = [], threading.Event(), threading.Event()


class Handler(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def do_GET(self):
        if self.path != "/__phone.html":
            return super().do_GET()
        body = PAGE.replace("POSTS", json.dumps(left())).encode()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_POST(self):
        r = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        self.send_response(204)
        self.end_headers()
        done.set() if r.get("end") else results.append(r)
        heard.set()


def left():
    return sorted(set(posts) - {r["post"] for r in results})


server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Handler, directory=DOCS))
threading.Thread(target=server.serve_forever, daemon=True).start()
for start in range(5):                       # now and then a headless Chrome stops before its first page: then another one does the rest
    if done.is_set():
        break
    if start:
        print(f"nothing from Chrome for 40 s, started again for {len(left())} posts", flush=True)
    profile = tempfile.TemporaryDirectory(ignore_cleanup_errors=True)
    chrome = subprocess.Popen([CHROME, "--headless=new", "--disable-gpu", "--no-first-run", "--hide-scrollbars", f"--user-data-dir={profile.name}", "--window-size=1400,1000",
                               f"http://127.0.0.1:{server.server_port}/__phone.html"], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    while heard.wait(40) and not done.is_set():
        heard.clear()
    chrome.kill()
    chrome.wait()
    profile.cleanup()

bad = 0
for r in sorted(results, key=lambda r: r["post"]):
    lines = [f"error: {r['error']}"] if "error" in r else [f"formula cut off by {o} px: {t}" for o, t in r["display"]] + [f"formula in the text sticks out by {o} px: {t}" for o, t in r["inline"]]
    if not lines and r.get("page", 0) > 0:
        lines = [f"the page is {r['page']} px too wide" + "".join(f"; {o} px: {t}" for o, t in r["other"][:3])]
    bad += bool(lines)
    for line in lines:
        print(f"FAIL {r['post']}: {line}")
missing = left()
if missing:
    print(f"FAIL not measured: {', '.join(missing[:10])}{' ...' if len(missing) > 10 else ''}")
print(f"{len(results)} posts at {WIDTH} px in {FONT}, {bad} that don't fit")
sys.exit(1 if bad or missing else 0)
