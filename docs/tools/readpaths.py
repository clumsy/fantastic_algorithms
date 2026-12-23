"""Reading order, from prereqs.py: check it, show it on each post, and draw it.

1. Checks that every edge names a listed post, that the edges form a DAG (no post is, through other posts,
   its own prerequisite), and that no edge is implied by a longer path, so prereqs.py stays minimal.
2. Under each post's title, writes "Read first" (its prerequisites, with what it needs from each) and "Leads
   to" (the posts that list it), between <!-- reading --> markers, replaced on every run.
3. Writes reading-paths.html: one left-to-right drawing per group of connected posts, largest first, and the
   list of posts that stand alone. map.js adds the reader's own marks to it.
"""
import html
import os
import re
import sys
from collections import defaultdict

TOOLS = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
from prereqs import PREREQS   # noqa: E402
from posts import POSTS       # noqa: E402

titles = {s: t for s, t, _, _ in POSTS}
tags = {s: tg for s, _, _, tg in POSTS}
order = [s for s, *_ in POSTS]
esc = lambda s: html.escape(s, quote=False)


def plain(t):
    """a reason with $TeX$ maths as plain text, for the drawings' tooltips, which MathJax does not typeset"""
    def one(m):
        x = m.group(1)
        x = re.sub(r"\\sqrt\{([^}]*)\}", r"√(\1)", x)
        x = re.sub(r"\\sqrt\s*", "√", x)
        x = re.sub(r"\^\{([^}]*)\}", r"^(\1)", x)
        x = re.sub(r"_\{([^}]*)\}|_(\w)", lambda v: v.group(1) or v.group(2), x)
        x = x.replace("\\log", "log").replace("\\lambda", "λ").replace("\\binom", "C")
        return x
    return re.sub(r"\$([^$]+)\$", one, t)

# 1. checks
before, after, why = defaultdict(list), defaultdict(list), {}
for post, first, reason in PREREQS:
    for s in (post, first):
        if s not in titles:
            sys.exit(f"prereqs.py: unknown post {s}")
    if post == first or (post, first) in why:
        sys.exit(f"prereqs.py: self or duplicate edge {post} <- {first}")
    why[(post, first)] = reason
    before[post].append(first)
    after[first].append(post)

state = {}
def visit(s, path):                              # depth-first search for a cycle through the prerequisites
    state[s] = 1
    for f in before[s]:
        if state.get(f) == 1:
            sys.exit("prereqs.py: cycle " + " <- ".join(path + [s, f]))
        if f not in state:
            visit(f, path + [s])
    state[s] = 2
for s in order:
    if s not in state:
        visit(s, [])

def reachable(src, skip):                       # posts reachable from src along "read first" edges, avoiding one edge
    seen, stack = set(), [src]
    while stack:
        x = stack.pop()
        for f in before[x]:
            if (x, f) != skip and f not in seen:
                seen.add(f); stack.append(f)
    return seen
for post, first, _ in PREREQS:
    if first in reachable(post, (post, first)):
        sys.exit(f"prereqs.py: {post} <- {first} is implied by a longer path; remove it")

# 2. the lines under each title
def link(s, prefix="../"):
    return f'<a href="{prefix}{s}/index.html">{esc(titles[s])}</a>'
START, END = "<!-- reading -->", "<!-- /reading -->"
changed = 0
for s in order:
    path = os.path.join(DOCS, s, "index.html")
    page = open(path).read()
    clean = re.sub(r"\n *" + re.escape(START) + r".*?" + re.escape(END), "", page, flags=re.S)
    parts = []
    firsts = sorted(before[s], key=order.index)
    nexts = sorted(after[s], key=order.index)
    if firsts:
        parts.append("Read first: " + "; ".join(f"{link(f)}, for {esc(why[(s, f)])}" for f in firsts) + ".")
    if nexts:
        parts.append("Leads to: " + ", ".join(link(n) for n in nexts) + ".")
    block = ""
    if parts:
        block = f'\n    {START}<p class="reading-order">' + " ".join(parts) + f' <a href="../reading-paths.html#{s}">Reading paths →</a></p>{END}'
    m = re.search(r"<h1>.*?</h1>", clean)
    if not m:
        sys.exit(f"{s}: no title")
    new = clean[:m.end()] + block + clean[m.end():]
    if new != page:
        open(path, "w").write(new); changed += 1

# 3. the drawings: weakly connected groups, laid out in layers by longest path from their first posts
parent = {s: s for s in order}
def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]; x = parent[x]
    return x
for post, first, _ in PREREQS:
    parent[find(post)] = find(first)
groups = defaultdict(list)
for s in order:
    groups[find(s)].append(s)
connected = sorted((g for g in groups.values() if len(g) > 1), key=lambda g: (-len(g), order.index(g[0])))
alone = [s for s in order if len(groups[find(s)]) == 1]

BOX_W, COL_W, LINE_H, PAD, GAP = 156, 200, 15, 7, 12
def wrap(t, width=22):
    lines, cur = [], ""
    for w in t.split():
        if cur and len(cur) + 1 + len(w) > width:
            lines.append(cur); cur = w
        else:
            cur = (cur + " " + w).strip()
    return lines + [cur]

def draw(g):
    """A layered (Sugiyama-style) drawing: columns by longest chain of prerequisites, dummy points where an
    arrow skips columns, rows ordered by barycentre sweeps to reduce crossings, then each node pulled towards
    the middle of its neighbours without overlapping the one above."""
    members = set(g)
    layer = {}
    def depth(s):
        if s not in layer:
            layer[s] = 1 + max((depth(f) for f in before[s] if f in members), default=-1)
        return layer[s]
    for s in g: depth(s)
    # edges through dummy points, one per skipped column
    preds, succs, height, chains = defaultdict(list), defaultdict(list), {}, {}
    for s in g: height[s] = len(wrap(titles[s])) * LINE_H + 2 * PAD
    for s in g:
        for f in before[s]:
            if f not in members: continue
            prev, chain = f, [f]
            for c in range(layer[f] + 1, layer[s]):
                d = ("dummy", s, f, c); layer[d] = c; height[d] = 2
                succs[prev].append(d); preds[d].append(prev); chain.append(d); prev = d
            succs[prev].append(s); preds[s].append(prev); chain.append(s)
            chains[(s, f)] = chain
    cols = defaultdict(list)
    for v in sorted(layer, key=lambda v: order.index(v) if isinstance(v, str) else order.index(v[1]) + 0.5):
        cols[layer[v]].append(v)
    ncol = max(cols) + 1
    def sweep(c, nbrs):
        rank = {v: i for cc in cols.values() for i, v in enumerate(cc)}
        def bary(v):
            ns = nbrs[v]
            return sum(rank[n] for n in ns) / len(ns) if ns else rank[v]
        cols[c].sort(key=lambda v: (bary(v), rank[v]))
    for _ in range(12):                              # alternate downward and upward sweeps
        for c in range(1, ncol): sweep(c, preds)
        for c in range(ncol - 2, -1, -1): sweep(c, succs)
    y = {}
    for c in range(ncol):                            # initial packing
        pos = 0
        for v in cols[c]: y[v] = pos; pos += height[v] + (GAP if isinstance(v, str) else 6)
    mid = lambda v: y[v] + height[v] / 2
    def place(c, nbrs):                              # pull towards neighbours, keeping the order and the gaps
        col = cols[c]
        want = [(sum(mid(n) for n in nbrs[v]) / len(nbrs[v]) - height[v] / 2) if nbrs[v] else y[v] for v in col]
        gap = [GAP if isinstance(v, str) else 6 for v in col]
        top = []                                     # forward pass: no overlap with the one above
        for i, v in enumerate(col):
            top.append(want[i] if i == 0 else max(want[i], top[-1] + height[col[i - 1]] + gap[i - 1]))
        bot = [0.0] * len(col)                       # backward pass: no overlap with the one below
        for i in range(len(col) - 1, -1, -1):
            bot[i] = want[i] if i == len(col) - 1 else min(want[i], bot[i + 1] - height[col[i]] - gap[i])
        for i, v in enumerate(col): y[v] = (top[i] + bot[i]) / 2
        for i in range(1, len(col)):                 # the average may overlap again: repair downwards
            y[col[i]] = max(y[col[i]], y[col[i - 1]] + height[col[i - 1]] + gap[i - 1])
    for _ in range(8):
        for c in range(1, ncol): place(c, preds)
        for c in range(ncol - 2, -1, -1): place(c, succs)
    top = min(y.values())
    for v in y: y[v] -= top - 6
    W = ncol * COL_W - (COL_W - BOX_W) + 12
    H = max(y[v] + height[v] for v in y) + 6
    x = lambda v: 6 + layer[v] * COL_W
    out = [f'<svg viewBox="0 0 {W:.0f} {H:.0f}" width="{W:.0f}" height="{H:.0f}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="reading order starting from {esc(titles[g[0]])}">']
    for (s, f), chain in chains.items():
        d = ""
        for a, b in zip(chain, chain[1:]):
            x1 = x(a) + (BOX_W if isinstance(a, str) else BOX_W / 2); y1 = mid(a)
            x2 = x(b) + (0 if isinstance(b, str) else BOX_W / 2); y2 = mid(b)
            if not d: d = f"M{x1:.0f},{y1:.0f}"
            elif not isinstance(a, str): d += f" L{x(a) + BOX_W / 2 + 20:.0f},{y1:.0f}"
            mx = (x1 + x2) / 2
            d += f" C{mx:.0f},{y1:.0f} {mx:.0f},{y2:.0f} {x2 - (6 if isinstance(b, str) else 20):.0f},{y2:.0f}"
        x2, y2 = x(s), mid(s)
        out.append(f'<g class="link" data-from="{f}" data-to="{s}"><path class="edge" d="{d}"><title>{esc(titles[s])} needs {esc(plain(why[(s, f)]))}</title></path>'
                   f'<path class="arrow" d="M{x2 - 7:.0f},{y2 - 4:.0f} L{x2:.0f},{y2:.0f} L{x2 - 7:.0f},{y2 + 4:.0f} z"/></g>')
    for s in g:
        lines = wrap(titles[s])
        text = "".join(f'<tspan x="{x(s) + BOX_W / 2:.0f}" y="{y[s] + PAD + LINE_H * (k + 0.78):.0f}">{esc(t)}</tspan>' for k, t in enumerate(lines))
        out.append(f'<a href="{s}/index.html"><g class="node" id="{s}"><rect x="{x(s)}" y="{y[s]:.0f}" width="{BOX_W}" height="{height[s]}" rx="6"/>'
                   f'<text text-anchor="middle">{text}</text></g></a>')
    return "\n".join(out) + "\n</svg>"

sections = []
for g in connected:
    def descendants(r):                          # posts that build on r, directly or not
        seen, stack = set(), [r]
        while stack:
            for n in after[stack.pop()]:
                if n not in seen: seen.add(n); stack.append(n)
        return len(seen)
    hub = max(g, key=lambda r: (descendants(r), len(before[r]) + len(after[r]), -order.index(r)))
    roots = [s for s in g if not any(f in g for f in before[s])]
    sections.append(f'<h3>{esc(titles[hub])}</h3>\n<p>Start with ' + ", ".join(link(r, "") for r in roots) + '.</p>\n'
                    f'<div class="reading-map">\n{draw(g)}\n</div>')
alone_list = "".join(f"<li>{link(s, '')}</li>" for s in sorted(alone, key=lambda s: titles[s].lower()))
edges = len(PREREQS)
page = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8"/>
    <meta name="viewport" content="width=device-width, initial-scale=1"/>
    <title>Reading Paths - Fantastic Algorithms</title>
    <link rel="stylesheet" href="style.css" />
    <link rel="icon" href="favicon.svg" type="image/svg+xml" />
    <link rel="icon" href="favicon.png" type="image/png" sizes="64x64" />
    <link rel="apple-touch-icon" href="apple-touch-icon.png" />
    <script src="theme.js"></script>
    <script src="posts-data.js"></script>
    <script src="progress.js"></script>
    <script src="map.js"></script>
  </head>
  <body>
    <div id="wrapper">
      <nav class="home"><a href="index.html">← All posts</a></nav>
      <div id="content">
        <h1>Reading Paths</h1>
        <p>Most posts stand on their own, but some explain an idea by building on another post. An arrow from one post to another means the second is easier after the first; hover over a post to highlight everything to read before it and what it leads to, or over an arrow to see what it needs. Each drawing is one group of connected posts, read from left to right, named after the post most others build on.</p>
        <p id="my-map" aria-live="polite"></p>
{chr(10).join(sections)}
        <h3>Posts that stand alone</h3>
        <p>These posts need nothing else from this site.</p>
        <ul class="reading-alone">{alone_list}</ul>
      </div>
    </div>
    <script>
    // hovering or focusing a post highlights everything to read before it: all its ancestors, with the arrows
    // between them, and the arrows out of it to what it leads to (dashed); the rest of that drawing fades
    document.querySelectorAll('.reading-map svg').forEach(function (svg) {{
        var links = Array.prototype.slice.call(svg.querySelectorAll('.link')), into = {{}};
        links.forEach(function (l) {{ (into[l.dataset.to] = into[l.dataset.to] || []).push(l); }});
        function show(id) {{
            svg.classList.add('focus');
            svg.getElementById(id).classList.add('current');
            var seen = {{}}, stack = [id];
            seen[id] = true;
            while (stack.length) {{                  // walk the prerequisites back to the first posts
                var v = stack.pop();
                (into[v] || []).forEach(function (l) {{
                    l.classList.add('into');
                    var u = l.dataset.from;
                    if (!seen[u]) {{ seen[u] = true; stack.push(u); svg.getElementById(u).classList.add('near'); }}
                }});
            }}
            links.forEach(function (l) {{
                if (l.dataset.from === id) {{ l.classList.add('out'); svg.getElementById(l.dataset.to).classList.add('near'); }}
            }});
        }}
        function clear() {{
            svg.classList.remove('focus');
            links.forEach(function (l) {{ l.classList.remove('into', 'out'); }});
            svg.querySelectorAll('.near, .current').forEach(function (n) {{ n.classList.remove('near', 'current'); }});
        }}
        svg.querySelectorAll('a').forEach(function (a) {{
            var id = a.querySelector('.node').id;
            a.addEventListener('mouseenter', function () {{ show(id); }});
            a.addEventListener('focus', function () {{ show(id); }});
            a.addEventListener('mouseleave', clear);
            a.addEventListener('blur', clear);
        }});
    }});
    </script>
  </body>
</html>
"""
out_path = os.path.join(DOCS, "reading-paths.html")
old = open(out_path).read() if os.path.exists(out_path) else ""
if page != old:
    open(out_path, "w").write(page)
print(f"readpaths: {edges} edges, {len(connected)} groups, {len(alone)} standalone posts, {changed} posts updated")
