"""Labels of the figures and margin cues, with their maths typeset by MathJax like the maths in the text.

A label is written as plain text, "log2(1/eps) from 2 to 9", and mark() finds the maths in it: here log2(1/eps), which
becomes \\log_2(1/\\varepsilon). Where it can't know, the label says so itself:
  Tex(r"the $k$-th $a$ in $L$")     the maths is what stands between $ signs, as TeX; \\$ is a dollar
  Plain("a = b")                  no maths at all
label() draws the words as text and the maths as one outline per formula, side by side. The outlines come from
mathsvg.json, a cache that mathsvg.js fills with MathJax when a formula is new.
Used by svg.py (gen.py figures), cuelib.py (margin cues), mkpage.py (demos) and, for Graphviz figures, from build.sh:
  python3 mathlabel.py figure.svg ...
"""
import atexit
import html
import json
import os
import re
import subprocess
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(TOOLS, "mathsvg.json")


class Tex(str):
    """a label whose maths is marked with $ signs"""


class Plain(str):
    """a label without maths"""


# ---- finding the maths
SUB = dict(zip("₀₁₂₃₄₅₆₇₈₉₊₋ᵢⱼₖₙₘₚ", "0123456789+-ijknmp"))
SUP = dict(zip("⁰¹²³⁴⁵⁶⁷⁸⁹⁺⁻ᵃᵇᶜᵈᵉᵏᵐⁿᵖʳˢᵗˣʸⁱʲ·", "0123456789+-abcdekmnprstxyij."))
GREEK = {"α": "alpha", "β": "beta", "γ": "gamma", "δ": "delta", "ε": "varepsilon", "η": "eta", "θ": "theta", "λ": "lambda", "μ": "mu",
         "π": "pi", "ρ": "rho", "σ": "sigma", "τ": "tau", "φ": "varphi", "ω": "omega", "Δ": "Delta", "Θ": "Theta", "Σ": "sum", "Φ": "Phi", "Λ": "Lambda"}
SIGN = {"−": "-", "·": r"\cdot ", "×": r"\times ", "÷": r"\div ", "≤": r"\le ", "≥": r"\ge ", "≠": r"\ne ", "≈": r"\approx ", "≡": r"\equiv ",
        "→": r"\to ", "←": r"\leftarrow ", "⊕": r"\oplus ", "∈": r"\in ", "±": r"\pm ", "∞": r"\infty ", "∝": r"\propto ", "…": r"\dots ", "′": "'",
        "⌊": r"\lfloor ", "⌋": r"\rfloor ", "⌈": r"\lceil ", "⌉": r"\rceil ", "⟨": r"\langle ", "⟩": r"\rangle ", "∪": r"\cup ", "∩": r"\cap ",
        "⊆": r"\subseteq ", "°": r"^\circ ", "%": r"\%", "∨": r"\lor ", "∧": r"\land ", "¬": r"\lnot ", "‖": r"\,\|\,", "&": r"\mathbin{\&}", "{": r"\{", "}": r"\}", "∅": r"\emptyset "}
FUNCTIONS = {"log": r"\log ", "ln": r"\ln ", "mod": r"\bmod ", "min": r"\min", "max": r"\max", "gcd": r"\gcd", "det": r"\det", "exp": r"\exp",
             "lcm": r"\operatorname{lcm}", "opt": r"\operatorname{opt}", "xor": r"\operatorname{xor}"}
TOKEN = re.compile(r"""(?P<space>\s+)
  |(?P<log>log(?:2|₂|10)(?![\w]))
  |(?P<eps>(?:eps|epsilon)\b)
  |(?P<hex>0x[0-9A-Fa-f]+)
  |(?P<sci>\d+(?:\.\d+)?e[-+]?\d+(?!\w))
  |(?P<pmod>\(mod\ [^()]*\))
  |(?P<call>(?!(?:log|ln|mod|min|max|gcd|det|exp|lcm|opt|xor|sqrt)\()[A-Za-z][A-Za-z]+(?:\([A-Za-z]{2,}\)|(?=[(\[])))
  |(?P<product>(?:mn|dx|dy|abR|aR|bR)(?!\w))
  |(?P<index>[A-Za-z]\d+(?![\w]))
  |(?P<word>[A-Za-zÀ-ɏ][A-Za-zÀ-ɏ'’]*[A-Za-zÀ-ɏ]|[A-Za-z]’s)
  |(?P<num>\d+(?:,\d{3})*(?:\.\d+)?|\.\d+)
  |(?P<var>[A-Za-z]|[α-ωΔΘΣΦΛ])
  |(?P<sub>[₀-₉₊₋ᵢⱼₖₙₘₚ]+)|(?P<sup>[⁰¹²³⁴-⁹⁺⁻ᵃᵇᶜᵈᵉᵏᵐⁿᵖʳˢᵗˣʸⁱʲ]+(?:·[⁰¹²³⁴-⁹]+)?)
  |(?P<caret>\^(?:\([^()]*(?:\([^()]*\)[^()]*)*\)|\{[^{}]*\}|-?[\w.]+)|(?<=[A-Za-zα-ω])_(?:\{[^{}]*\}|[A-Za-z](?![A-Za-z])|\d+))
  |(?P<root>√(?:\((?:[^()]|\([^()]*\))*\)|[\w²³ⁿπσ.]+)|sqrt\((?:[^()]|\([^()]*\))*\))
  |(?P<open>[(\[{⌊⌈⟨])|(?P<close>[)\]}⌋⌉⟩])
  |(?P<dots>\.\.\.?|…)
  |(?P<rel><=|>=|!=|<-|->|[-+−]=|[=<>≤≥≠≈≡→←∈∝⊆])
  |(?P<bin>\|\||[-+−·×÷⊕±*/∪∩∨∧‖&])
  |(?P<mark>[!|∞′'°%∅¬])
  |(?P<stop>[,;:.?])
  |(?P<other>.)""", re.X)


def _tokens(s):
    return [(m.lastgroup, m.group(0)) for m in TOKEN.finditer(s)]


def _group(t, table):
    return "".join(table[c] for c in t)


def tex(tokens):
    """the TeX of a run of tokens"""
    out = []
    for i, (k, t) in enumerate(tokens):
        if k == "space":
            continue
        elif k == "log":
            out.append(r"\log_{10}" if "10" in t else r"\log_2")
            if i + 1 < len(tokens) and tokens[i + 1][0] == "space":
                out.append(" ")
        elif k == "eps":
            out.append(r"\varepsilon ")
        elif k == "sci":
            a, e = re.split("e", t)
            out.append(a if int(e) == 0 else ("" if a == "1" else a + r"\times ") + "10^{" + str(int(e)) + "}")
        elif k == "pmod":
            out.append(r"\ (\mathrm{mod}\ " + tex(_tokens(t[5:-1])) + ")")
        elif k == "call":
            name, _, arg = t.partition("(")
            out.append(r"\operatorname{" + name + "}" + (r"(\text{" + arg[:-1] + "})" if arg else ""))
        elif k == "product":
            out.append(t)
        elif k == "index":
            out.append(t[0] + "_{" + t[1:] + "}")
        elif k == "word":
            out.append(FUNCTIONS[t] if t in FUNCTIONS else r"\text{" + t + "}")
        elif k == "num":
            out.append(t.replace(",", "{,}"))
        elif k == "var":
            out.append("\\" + GREEK[t] + " " if t in GREEK else t)
        elif k == "sub":
            out.append("_{" + _group(t, SUB) + "}")
        elif k == "sup":
            out.append("^{" + _group(t, SUP) + "}")
        elif k == "caret":
            body = t[1:]
            if body[0] in "({" and body[-1] in ")}":
                body = body[1:-1]
            out.append(t[0] + "{" + tex(_tokens(body)) + "}")
        elif k == "root":
            body = t[1:] if t[0] == "√" else t[4:]
            if body[0] == "(":
                body = body[1:-1]
            out.append(r"\sqrt{" + tex(_tokens(body)) + "}")
        elif k == "rel":
            out.append({"<=": r"\le ", ">=": r"\ge ", "!=": r"\ne ", "<-": r"\leftarrow ", "->": r"\to ", "+=": r"\mathrel{+}=", "-=": r"\mathrel{-}=", "−=": r"\mathrel{-}="}.get(t) or SIGN.get(t, t))
        elif k == "bin":
            if out and i == len(tokens) - 1:
                out.append(r"\:")                 # |u| × shadow: TeX would set the × tight, as it sees no right side
            out.append(r"\cdot " if t == "*" else r"\,\|\," if t == "||" else SIGN.get(t, t))
        elif k == "dots":
            out.append(r"\dots " if t != ".." else r"\text{..}")
        else:
            out.append(SIGN.get(t, t))
    return re.sub(r" +", " ", "".join(out)).strip()


STRONG = {"log", "eps", "sci", "sub", "sup", "caret", "root"}


def _is_maths(run):
    """does a run of tokens without words hold maths, or just numbers and punctuation?"""
    kinds = [k for k, _ in run if k != "space"]
    text = "".join(t for _, t in run)
    if not kinds:
        return False
    if STRONG & set(kinds) or re.search(r"[α-ωΔΘΣΦΛ≤≥≠≈≡∞⊕∈⌊⌈√±∝¬∪∩]|\d!|^(det|gcd|lcm|min|max) [=<>]|\b(log|ln) |^(gcd|lcm|min|max)\(|^[<>] ?\w+$|^[(\[][A-Za-z](, ?[A-Za-z])+[)\]]$", text):
        return True
    if kinds[0] == "call" and len(kinds) > 1 and kinds[1] == "open" and re.fullmatch(r"\w+\([\d, ]*\)", text) or kinds == ["call"]:
        return False                              # find(7): code
    if re.fullmatch(r"\d+s", text):
        return False                              # "received 1s"
    letters = [t for k, t in run if k in ("var", "index", "product")]
    if not letters:
        return bool(re.search(r"\d *(?:[-+−·×÷⊕]|mod) *[-−+]?\d", text) and re.search("[=<>]", text))      # 25 · 4 = 100, but not 3/8 or 0.4 = 40%
    if re.fullmatch(r"\d+[A-Z]", text):
        return False                              # 2D, or a byte: 3C
    if len(kinds) == 1 or {"index", "product"} & set(kinds):
        return kinds != ["var"]                   # h1; a lone letter is decided by mark()
    # an operator next to a variable, or a variable applied to something: x + 1, n = 5, f(3), a[i], n/2, 3x
    return bool(re.search(r"[A-Za-z]\d* ?(?:[<>]=|[-+−·×÷*/=<>→←|!∨∧&]) ?[-−+¬]?[\w(\[{⟨|.]|[\w)\]|] ?[-+−·×÷*/=<>→←|] ?[A-Za-z]|[A-Za-z]\d*[(\[]|\d[A-Za-z]|[A-Za-z] mod |\|[^|]+\||[A-Za-z]['′]$|^[-+−×÷] ?[A-Za-z]", text))


def _runs(tokens):
    """split tokens into (is maths, tokens): maths is cut at words, and at commas, semicolons and wide gaps outside brackets"""
    out, cur, depth = [], [], 0

    def flush():
        nonlocal cur
        if not cur:
            return
        run, cur = cur, []
        cut(run)

    def cut(run):
        head, tail = [], []
        def edge(tok, last):
            return tok[0] in ("space", "stop", "other") or (last and tok[0] == "mark" and tok[1] == "'" and len(run) != 2)
        def trim():
            while run and edge(run[0], False): head.append(run.pop(0))
            while run and edge(run[-1], True): tail.insert(0, run.pop())
        trim()
        if run and run[-1][1] == "-":             # the k-th, or a dash before the next word
            tail.insert(0, run.pop()); trim()
        while run:                                # brackets without a partner belong to the words around
            stack, lone = [], None
            for i, (k, _) in enumerate(run):
                if k == "open": stack.append(i)
                elif k == "close":
                    if stack: stack.pop()
                    else: lone = i; break
            if lone is None and stack: lone = stack[0]
            if lone is None: break
            elif lone == 0: head.append(run.pop(0))
            elif lone == len(run) - 1: tail.insert(0, run.pop())
            else:
                out.append((False, head)); cut(run[:lone]); cut(run[lone:]); out.append((False, tail))
                return
            trim()
        out.extend([(False, head), (_is_maths(run), run), (False, tail)])

    for i, (k, t) in enumerate(tokens):
        after = tokens[i + 1] if i + 1 < len(tokens) else ("", "")
        before = tokens[i - 1] if i else ("", "")
        then = tokens[i + 2][0] if i + 2 < len(tokens) and after[0] == "space" else ""
        starts = after[1] == "(" or then == "rel" or t in ("log", "ln") and then in ("num", "var")        # max(a, b), det = 0, log n
        if k == "word" and not (t in FUNCTIONS and (starts or cur and (after[0] in ("open", "space") or before[0] == "space"))):
            flush(); out.append((False, [(k, t)])); depth = 0
        elif depth == 0 and (k == "stop" and after[0] in ("space", "") or k == "other" or k == "space" and len(t) > 1):
            flush(); out.append((False, [(k, t)]))
        else:
            if depth == 0 and t == "(" and before[0] == "space" and i > 1 and tokens[i - 2][0] in ("var", "index", "num", "close"):
                inside = re.match(r"\(((?:[^()]|\([^()]*\))*)\)", "".join(x for _, x in tokens[i:]))
                if inside and re.search(r"[=≤≥<>]", inside.group(1)):
                    flush()                       # u (b(u) = 2): a remark, not a factor
            if k == "open": depth += 1
            if k == "close": depth = max(0, depth - 1)
            cur.append((k, t))
    flush()
    return [(m, r) for m, r in out if r]


def mark(s, italic=False):
    """the label as [(is maths, text or TeX), ...]"""
    s = str.__str__(s) if isinstance(s, str) else str(s)
    if re.fullmatch(r"[A-Za-z]", s):
        return [(italic, s)]                      # a node or an axis: a variable where the figure sets it in italics
    found = _runs(_tokens(s))
    if italic and re.fullmatch(r"[A-Za-z](\[\w\]|\(\w\))?", s):
        return [(True, s)]
    maths, words = any(m for m, _ in found), any(k == "word" and t not in FUNCTIONS for _, run in found for k, t in run)
    texts = ["".join(t for _, t in run) for _, run in found] + ["", ""]
    out = []
    for i, (m, run) in enumerate(found):
        text = texts[i]
        # a lone letter is a variable beside words (unless it is "a"), and a capital one beside other maths; but not in k-means
        if not m and re.fullmatch("[b-z]" if words and not maths else "[b-zA-HJ-Z]" if maths else "(?!)", text):
            m = texts[i + 1] != "-" or texts[i + 2] == "th"
        if text == "a" and (re.match(r"a, [b-z]\b", "".join(texts[i:])) or re.search(r"\b[b-z], a$", "".join(texts[:i + 1]))):
            m = True                              # a, b
        text = tex(run) if m else text
        if out and out[-1][0] == m and not m:
            out[-1] = (m, out[-1][1] + text)
        else:
            out.append((m, text))
    return out


def parts(s, italic=False):
    if isinstance(s, Plain):
        return [(False, str(s))]
    if isinstance(s, Tex):
        pieces = re.split(r"(?<!\\)\$", s)
        return [(i % 2 == 1, t.replace(r"\$", "$")) for i, t in enumerate(pieces) if t]
    return mark(s, italic)


# ---- typesetting: the outlines, from the cache or from MathJax
_glyphs, _cache = json.load(open(CACHE)) if os.path.exists(CACHE) else ({}, {})
_node, _new = None, False


def _place(d, x, y, k, ys):
    """a glyph's outline, y upwards, scaled by k and moved to (x, y), y downwards, in whole units. After the first point the
    commands are relative, so a glyph looks the same wherever it stands, which compresses well. Its heights are added to ys"""
    out, px, py, sx, sy = [], 0, 0, 0, 0
    for c, args in re.findall(r"([A-Za-z])([^A-Za-z]*)", d):
        n = [float(v) for v in re.findall(r"-?\d*\.?\d+", args)]
        X, Y = (lambda v: round(x + k * v)), (lambda v: -round(y + k * v))
        if c == "Z":
            out.append("z"); px, py = sx, sy
            continue
        if c == "H": rel, px = [X(n[0]) - px], X(n[0])
        elif c == "V": rel, py = [Y(n[0]) - py], Y(n[0])
        elif c in "MLQTCS":
            at = [Y(v) if i % 2 else X(v) for i, v in enumerate(n)]
            if c == "M": sx, sy = at[-2:]
            rel = [v - (py if i % 2 else px) for i, v in enumerate(at)]
            if not out: c, rel = "", at
            px, py = at[-2:]
        else:
            raise ValueError(f"unexpected outline command {c}")
        ys.append(py)
        out.append((c.lower() or "M") + " ".join(map(str, rel)).replace(" -", "-"))
    return "".join(out)


def outline(t):
    """[width, height, depth, path] of a formula, in thousandths of an em, y downwards"""
    (w, *parts), ys = _typeset(t), []
    d = "".join(_place(_glyphs[p[0]], *p[1:], ys) if isinstance(p[0], str) else
                _place(f"M{p[0]} {p[1]}H{p[0] + p[2]}V{p[1] + p[3]}H{p[0]}Z", 0, 0, 1, ys) for p in parts)
    return w, -min(ys), max(ys), d


def _typeset(t):
    global _node, _new
    if t not in _cache:
        if _node is None:
            _node = subprocess.Popen(["node", os.path.join(TOOLS, "mathsvg.js")], stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            _node.stdin.write(json.dumps(t) + "\n"); _node.stdin.flush()
            line = _node.stdout.readline()
        except BrokenPipeError:
            line = ""
        if not line:
            sys.exit(f"mathsvg.json has no outline of {t}, and MathJax is not installed; mathsvg.js says how\n{_node.stderr.read()[-400:]}")
        got = json.loads(line)
        if "error" in got:
            sys.exit(f"MathJax can't typeset {t}: {got['error']}")
        _cache[t] = [got["w"], *got["parts"]]
        _glyphs.update(got["glyphs"])
        _new = True
    return _cache[t]


@atexit.register
def _save():
    if _new:
        lines = lambda d: "{\n" + ",\n".join(f"{json.dumps(k, ensure_ascii=False)}: {json.dumps(d[k], separators=(',', ':'))}" for k in sorted(d)) + "\n}"
        with open(CACHE, "w") as f:
            f.write("[" + lines(_glyphs) + ",\n" + lines(_cache) + "]\n")


# ---- drawing
# widths of the characters from the space to ~ in thousandths of an em, and of a few others
WIDTHS = {
    "times": ([250, 333, 408, 500, 500, 833, 778, 180, 333, 333, 500, 564, 250, 333, 250, 278, 500, 500, 500, 500, 500, 500, 500, 500, 500, 500, 278, 278,
               564, 564, 564, 444, 921, 722, 667, 667, 722, 611, 556, 722, 722, 333, 389, 722, 611, 889, 722, 722, 556, 722, 667, 556, 611, 722, 722, 944,
               722, 722, 611, 333, 278, 333, 469, 500, 333, 444, 500, 444, 500, 444, 333, 500, 500, 278, 278, 500, 278, 778, 500, 500, 500, 500, 333, 389,
               278, 500, 500, 722, 500, 500, 444, 480, 200, 480, 541],
              {"’": 333, "‘": 333, "“": 444, "”": 444, "–": 500, "—": 1000, "…": 1000, "·": 250, "×": 564, "→": 1000}, 500),
    "sans": ([278, 278, 355, 556, 556, 889, 667, 191, 333, 333, 389, 584, 278, 333, 278, 278, 556, 556, 556, 556, 556, 556, 556, 556, 556, 556, 278, 278,
              584, 584, 584, 556, 1015, 667, 667, 722, 722, 667, 611, 778, 722, 278, 500, 667, 556, 833, 722, 778, 667, 778, 722, 667, 611, 722, 667, 944,
              667, 667, 611, 278, 278, 278, 469, 556, 333, 556, 556, 500, 556, 556, 278, 556, 556, 222, 222, 500, 222, 833, 556, 556, 556, 556, 333, 500,
              278, 556, 500, 722, 500, 500, 500, 334, 260, 334, 584],
             {"’": 222, "‘": 222, "“": 333, "”": 333, "–": 556, "—": 1000, "…": 1000, "·": 278, "×": 584, "→": 1000}, 556),
}
SCALE = {"times": 1.03, "sans": 1.1}               # so that the letters of both are about equally tall


def width(t, font, size):
    base, more, rest = WIDTHS[font]
    return sum(base[ord(c) - 32] if 32 <= ord(c) < 127 else more.get(c, rest) for c in t) * size / 1000


def label(x, y, s, size, fill, anchor="middle", font="times", attrs="", italic=False, box=False):
    """the label as SVG with its anchor at (x, y), or None when it holds no maths and is drawn as before. attrs are the
    attributes of its text; box adds data-box="left top right bottom" for margin.py"""
    ps = parts(s, italic)
    if not any(m for m, _ in ps):
        return None
    k = SCALE[font] * size / 1000
    laid, w, up, down = [], 0, 0, 0
    for i, (m, t) in enumerate(ps):
        if m:
            o = outline(t)
            laid.append((True, w, o, 0)); w += o[0] * k
            up, down = max(up, o[1] * k), max(down, o[2] * k)
        else:
            lead = len(t) - len(t.lstrip())
            inner = t.strip()
            if inner:
                laid.append((False, w + width(t[:lead], font, size), inner, width(inner, font, size)))
                up, down = max(up, 0.7 * size), max(down, 0.21 * size if re.search("[gjpqy(),;|]", inner) else 0)
            w += width(t, font, size)
    x0 = float(x) - (w / 2 if anchor == "middle" else w if anchor == "end" else 0)
    out = []
    n = lambda v: f"{v:.2f}".rstrip("0").rstrip(".")
    for m, dx, t, tw in laid:
        if m:
            out.append(f'<path transform="translate({n(x0 + dx)},{n(float(y))}) scale({k:.5f})" fill="{fill}" d="{t[3]}"/>')
        else:
            fit = f' textLength="{n(tw)}"' if len(t) > 2 else ""     # another font than expected keeps to its place
            out.append(f'<text x="{n(x0 + dx)}" y="{n(float(y))}" text-anchor="start"{fit} font-size="{size}" fill="{fill}"{attrs}>{html.escape(t)}</text>')
    note = f' data-box="{n(x0)} {n(float(y) - up)} {n(x0 + w)} {n(float(y) + down)}"' if box else ""
    return f'<g{note}>' + "".join(out) + "</g>"


def graphviz(svg):
    """a drawing by dot, with the maths in its labels typeset; a label with $ signs is read as Tex"""
    def one(m):
        a = dict(re.findall(r'([\w-]+)="([^"]*)"', m.group(1)))
        s = html.unescape(m.group(2))
        got = label(a["x"], a["y"], Tex(s) if s.count("$") > 1 else s, float(a["font-size"]), a.get("fill", "black"), a.get("text-anchor", "start"),
                    attrs=f' font-family="{a.get("font-family", "Times,serif")}"')
        return got or m.group(0)
    return re.sub(r"<text ([^>]*)>([^<]*)</text>", one, svg)


if __name__ == "__main__":
    for path in sys.argv[1:]:
        old = open(path).read()
        new = graphviz(old)
        if new != old:
            open(path, "w").write(new)
