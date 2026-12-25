"""Tell search engines and link previews what every page is about: a description, its address and the Open Graph tags in
each page's head, and docs/sitemap.xml with all pages. The posts' descriptions come from posts.py, the others from PAGES.

Idempotent: the tags stand between <!-- preview --> marks after the title and are replaced on every run. It runs after
the tools that write the pages.
"""
import html
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
from posts import POSTS               # noqa: E402
from sitepage import write_file       # noqa: E402

SITE = "https://clumsy.github.io/fantastic_algorithms/"
PAGES = {
    "index.html": "Short, illustrated posts on algorithms and data structures, each with the intuition, the complexity and a demo that runs in the page.",
    "find.html": "You have a problem and don't know what it is called: a few yes-or-no questions lead to the algorithms that solve it.",
    "quiz.html": "How would you find a modular inverse, or the closest restaurant? Name the algorithm for over a thousand problems, picked from four or typed from memory.",
    "today.html": "Ten questions a day about algorithms: what you are about to forget, what you missed, and something new. Then one post to read.",
    "review.html": "Five questions a day about the algorithms you have read about, asked again just before you would forget them.",
    "reading-paths.html": "Choose an algorithm and see what to read before it, step by step, and what it leads to. With a map of all the posts.",
    "lookalikes.html": "Pairs of algorithms that are easily mixed up, and the one difference that tells which to take.",
    "complexity.html": "Time and memory of every algorithm and data structure on this site, on one page.",
}
LONGEST = 200                         # characters of a description; previews and search results show less

SIGNS = {"log": "log", "ln": "ln", "min": "min", "max": "max", "bmod": "mod", "times": "×", "cdot": "·", "pm": "±", "oplus": "⊕", "equiv": "≡", "dots": "…",
         "le": "≤", "ge": "≥", "ne": "≠", "to": "→", "lfloor": "⌊", "rfloor": "⌋", "lceil": "⌈", "rceil": "⌉", "ell": "ℓ", "infty": "∞",
         "alpha": "α", "beta": "β", "varepsilon": "ε", "eta": "η", "lambda": "λ", "mu": "μ", "sigma": "σ", "varphi": "φ", "pi": "π", "Delta": "Δ"}
UP = dict(zip("0123456789+-()nkabdmrwptx", "⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻⁽⁾ⁿᵏᵃᵇᵈᵐʳʷᵖᵗˣ"))
DOWN = dict(zip("0123456789", "₀₁₂₃₄₅₆₇₈₉"))


def maths(t):
    """$TeX$ as plain characters: O(n \\log n) becomes O(n log n), 2^{-k} becomes 2⁻ᵏ, \\sqrt n becomes √n"""
    t = re.sub(r"\\binom\{([^{}]*)\}\{([^{}]*)\}", r"C(\1, \2)", t)
    t = re.sub(r"\\pmod\{?\s*([^{}\s$])\}?", r" (mod \1)", t)
    t = re.sub(r"\\sqrt\s*\{([^{}]*)\}", lambda m: "√" + (m[1] if len(m[1]) == 1 else f"({m[1]})"), t)
    t = re.sub(r"\\sqrt\s*(\\?\w)", r"√\1", t)
    t = t.replace("^\\circ", "°").replace("\\%", "%").replace("\\,", " ").replace("\\{", "{").replace("\\}", "}")
    unknown = [c for c in re.findall(r"\\([A-Za-z]+)", t) if c not in SIGNS]
    if unknown:
        sys.exit(f"meta.py: no plain sign for \\{unknown[0]} in ${t}$")
    # a word such as log keeps apart from the letter after it, and a space stays around operators: 1 - α, but μG
    t = re.sub(r"\\([A-Za-z]+)( ?)(?=(.?))", lambda m: SIGNS[m[1]] + (" " if m[3].isalnum() and SIGNS[m[1]].isascii() else
                                                                    m[2] if SIGNS[m[1]] in "×·±⊕≡≤≥≠→" or not m[3].isalnum() else ""), t)
    t = re.sub(r" (?=[⌉⌋])|(?<=[⌈⌊]) ", "", t)
    t = re.sub(r"(?<=[\w)])(log|ln|mod|min|max)\b", r" \1", t)

    def script(m):
        body = m[2].strip("{}")
        table = UP if m[1] == "^" else DOWN
        return "".join(table[c] for c in body) if all(c in table for c in body) else m[1] + (body if len(body) == 1 else f"({body})")
    return re.sub(r"([\^_])(\{[^{}]*\}|.)", script, t)


def plain(desc):
    t = re.sub(r"\$([^$]+)\$", lambda m: maths(m[1]), html.unescape(desc))
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", t)).strip()
    if len(t) > LONGEST:
        t = t[:LONGEST].rsplit(" ", 1)[0].rstrip(" ,;:-–") + "…"
    return t


about = {**PAGES, **{f"{s}/index.html": plain(d) for s, _, d, _ in POSTS}}
found = {f for f in os.listdir(DOCS) if f.endswith(".html")}
if found != set(PAGES):
    sys.exit(f"meta.py: describe these pages in PAGES, or remove them: {sorted(found ^ set(PAGES))}")

changed = 0
for page, text in about.items():
    path = os.path.join(DOCS, page)
    old = open(path).read()
    new = re.sub(r"\n *<!-- preview -->.*?<!-- /preview -->", "", old, count=1, flags=re.S)
    m = re.search(r"<title>(.*?)</title>", new, re.S)
    q, at = html.escape(text, quote=True), SITE + page.removesuffix("index.html")
    tags = [f'<meta name="description" content="{q}"/>', f'<link rel="canonical" href="{at}"/>',
            f'<meta property="og:type" content="{"article" if "/" in page else "website"}"/>', '<meta property="og:site_name" content="Fantastic Algorithms"/>',
            f'<meta property="og:title" content="{html.escape(html.unescape(m[1].removesuffix(" - Fantastic Algorithms")), quote=True)}"/>',
            f'<meta property="og:description" content="{q}"/>', f'<meta property="og:url" content="{at}"/>',
            f'<meta property="og:image" content="{SITE}apple-touch-icon.png"/>', '<meta name="twitter:card" content="summary"/>']
    new = new[:m.end()] + "\n    <!-- preview -->" + "".join(f"\n    {t}" for t in tags) + "\n    <!-- /preview -->" + new[m.end():]
    if new != old:
        open(path, "w").write(new)
        changed += 1
write_file("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
           "".join(f"<url><loc>{SITE}{p.removesuffix('index.html')}</loc></url>\n" for p in about) + "</urlset>\n")
print(f"previews: {len(about)} pages described, {changed} updated")
