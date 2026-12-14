"""Light highlighting for the pseudocode blocks (<pre><code>) of every post, written into the pages so no script is
needed: keywords, function names, numbers and strings, arrows and comparisons, and comments get a <span class="tk-…">
each; style.css colours them with the theme's own colours. Idempotent: old spans are removed and the block is
tokenised again, so the text in the page stays the source.

Comments are # (a # followed by a space, at the start of a line or after a space) to the end of the line; // is
still recognised. A helper that another post implements is linked: <a href="../slug/index.html">name</a>.
"""
import glob
import html
import os
import re

DOCS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEYWORDS = {"if", "then", "else", "elif", "for", "each", "in", "while", "repeat", "until", "return", "let", "do",
            "and", "or", "not", "break", "continue", "function", "def", "yield", "end", "loop", "foreach"}
TOKEN = re.compile(r"""
    (?P<com>//[^\n]*|(?:(?<=\s)|^)\#\ [^\n]*)
  | (?P<str>"[^"\n]*")
  | (?P<fn>[A-Za-z_][A-Za-z_0-9']*)(?=\()
  | (?P<word>[A-Za-z_][A-Za-z_0-9']*)
  | (?P<num>\d+(?:\.\d+)?)
  | (?P<op><-|->|<=|>=|==|!=|:=|←|→|≤|≥|≠)
  | (?P<other>[\s\S])
""", re.X | re.M)
BLOCK = re.compile(r"<pre><code>([\s\S]*?)</code></pre>")


def highlight(src):
    out = []
    for m in TOKEN.finditer(src):
        kind, text = m.lastgroup, m.group(0)
        e = html.escape(text, quote=False)
        if kind == "word":
            out.append(f'<span class="tk-kw">{e}</span>' if text in KEYWORDS else e)
        elif kind == "other":
            out.append(e)
        else:
            out.append(f'<span class="tk-{kind}">{e}</span>')
    return "".join(out)


LINK = re.compile(r'(<a href="[^"]*">|</a>)')


def page(h):
    """links in a block (a helper named after the post that implements it) are kept as they are; the text between
    them is highlighted"""
    def one(m):
        parts = LINK.split(re.sub(r'</?span[^>]*>', "", m.group(1)))
        return "<pre><code>" + "".join(p if LINK.fullmatch(p) else highlight(html.unescape(p)) for p in parts) + "</code></pre>"
    return BLOCK.sub(one, h)


done = blocks = 0
for path in sorted(glob.glob(os.path.join(DOCS, "*", "index.html"))):
    h = open(path).read()
    h2 = page(h)
    blocks += len(BLOCK.findall(h))
    if h2 != h:
        open(path, "w").write(h2)
        done += 1
print(f"codehl: {blocks} code blocks, {done} pages rewritten")
