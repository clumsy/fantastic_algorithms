"""Named formulas in the posts' prose ("Gauss's formula", "Euler's criterion", "the shoelace formula") get a dotted
underline, and clicking one opens a small box with the formula itself (docs/formula.js, typeset by MathJax).

Each entry is (phrase, TeX, options). The phrase is matched as written, outside links, headings, pseudocode, maths,
figures, margin cues and the demo. Options: "only" (posts where the phrase means this formula) and "skip" (posts
where it means something else), or "per" (a different TeX for some posts). Idempotent: old wrappers are removed and
the text is wrapped again, so the page text stays the source.
"""
import glob
import html
import os
import re

DOCS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

FORMULAS = [
    ("Gauss's formula", r"x = \sum_i r_i\, M_i \left(M_i^{-1} \bmod m_i\right) \bmod M, \qquad M_i = M / m_i", {}),
    ("Garner's algorithm", r"x = \sum_i v_i\, w_i, \qquad v_i = \Big(r_i - \sum_{j < i} v_j\, w_j\Big)\, w_i^{-1} \bmod m_i, \qquad w_i = m_1 \cdots m_{i-1}", {"only": {"chinese-remainder"}}),
    ("Garner's formula", r"m = m_2 + q \left( (m_1 - m_2)\, q^{-1} \bmod p \right)", {}),
    ("shoelace formula", r"A = \tfrac12 \sum_{i=1}^{n} \left(x_i\, y_{i+1} - x_{i+1}\, y_i\right)", {}),
    ("Pick's theorem", r"A = I + \tfrac{B}{2} - 1", {}),
    ("Pick's formula", r"A = I + \tfrac{B}{2} - 1", {}),
    ("Ehrhart polynomial", r"L(t) = A\, t^2 + \tfrac{B}{2}\, t + 1", {}),
    ("Euler's criterion", r"a^{(p-1)/2} \equiv \left(\tfrac{a}{p}\right) = \begin{cases} 1 & a \text{ a square} \\ -1 & \text{otherwise} \end{cases} \pmod p", {}),
    ("Fermat's little theorem", r"a^{p-1} \equiv 1 \pmod p \quad \text{for a prime } p \nmid a", {}),
    ("Euler's theorem", r"a^{\varphi(n)} \equiv 1 \pmod n \quad \text{for } \gcd(a, n) = 1", {"skip": {"chinese-postman"}}),
    ("Wilson's theorem", r"(p - 1)! \equiv -1 \pmod p \quad \text{for a prime } p", {}),
    ("Lagrange's theorem", r"|H| \text{ divides } |G| \text{ for a subgroup } H \text{ of } G\text{; so } \operatorname{ord}(a) \mid \varphi(n)", {}),
    ("Lucas' theorem", r"\binom{n}{k} \equiv \prod_i \binom{n_i}{k_i} \pmod p, \quad n_i, k_i \text{ the base-}p\text{ digits}", {}),
    ("Kummer's theorem", r"\nu_p\!\left(\tbinom{n}{k}\right) = \text{the number of carries when } k + (n - k) \text{ is added in base } p", {}),
    ("Eisenstein's lemma", r"\left(\tfrac{q}{p}\right) = (-1)^{\sum_{x=1}^{(p-1)/2} \lfloor q x / p \rfloor}", {}),
    ("Korselt's criterion", r"\begin{aligned} &n \text{ is a Carmichael number} \iff n \text{ is composite, squarefree, and} \\ &(p - 1) \mid (n - 1) \text{ for every prime } p \mid n \end{aligned}", {}),
    ("Bézout's identity", r"a x + b y = \gcd(a, b) \text{ for some integers } x, y", {}),
    ("Lamé's theorem", r"\text{steps of Euclid's algorithm} \lesssim \log_\varphi \min(a, b), \qquad \varphi = \tfrac{1 + \sqrt 5}{2}", {}),
    ("Cayley's formula", r"\#\{\text{labelled trees on } n \text{ vertices}\} = n^{n-2}", {}),
    ("Euler's formula", r"V - E + F = 2 \quad \text{for a connected plane graph}", {}),
    ("Kraft inequality", r"\sum_i 2^{-\ell_i} \le 1", {}),
    ("Gibbs' inequality", r"D(p \,\|\, q) = \sum_i p_i \log_2 \frac{p_i}{q_i} \ge 0", {}),
    ("Markov's inequality", r"P(X \ge a) \le \frac{E[X]}{a} \quad \text{for } X \ge 0", {}),
    ("Hoeffding's lemma", r"E\!\left[e^{\lambda (X - E X)}\right] \le e^{\lambda^2 (b - a)^2 / 8} \quad \text{for } a \le X \le b", {}),
    ("union bound", r"P\Big(\bigcup_i A_i\Big) \le \sum_i P(A_i)", {}),
    ("binomial theorem", r"(x + y)^n = \sum_{k=0}^{n} \binom{n}{k} x^k y^{n-k}", {}),
    ("Parseval's theorem", r"\sum_t |x_t|^2 = \frac{1}{n} \sum_f |X_f|^2", {}),
    ("Parseval's identity", r"\sum_S \hat f(S)^2 = N \sum_x f(x)^2 \quad \text{for the unnormalised transform of length } N", {}),
    ("Schwartz-Zippel lemma", r"P\big[p(r_1, \dots, r_n) = 0\big] \le \frac{d}{|S|} \quad \text{for } p \ne 0 \text{ of degree } d,\ r_i \text{ uniform in } S", {}),
    ("Taylor's theorem", r"f(r) = f(x) + (r - x) f'(x) + \tfrac12 (r - x)^2 f''(\xi) \quad \text{for some } \xi \text{ between } x \text{ and } r", {}),
    ("Heron's rule", r"x \leftarrow \tfrac12 \left(x + \frac{a}{x}\right) \quad \text{converges to } \sqrt a", {}),
    ("Babylonian rule", r"x \leftarrow \tfrac12 \left(x + \frac{a}{x}\right) \quad \text{converges to } \sqrt a", {}),
    ("Cauchy-Binet formula", r"\det(A B) = \sum_{|S| = m} \det\big(A_{[\cdot,\, S]}\big) \det\big(B_{[S,\, \cdot]}\big) \quad \text{for } A \text{ of size } m \times n", {}),
    ("Kirchhoff's matrix-tree theorem", r"\tau(G) = \det L_0, \quad L = D - A \text{ with one row and column deleted}", {}),
    ("Lagrange interpolation", r"f(x) = \sum_i y_i \prod_{j \ne i} \frac{x - x_j}{x_i - x_j}", {}),
    ("Forney's formula", r"e_j = \frac{X_j\, \Omega(X_j^{-1})}{\Lambda'(X_j^{-1})}, \qquad \Omega(x) = S(x)\, \Lambda(x) \bmod x^{n-k}", {}),
    ("Machin's formula", r"\frac{\pi}{4} = 4 \arctan\frac{1}{5} - \arctan\frac{1}{239}", {}),
    ("Cramer's rule", r"x_i = \frac{\det A_i}{\det A}, \quad A_i = A \text{ with column } i \text{ replaced by } b", {}),
    ("Pascal's rule", r"\binom{n}{k} = \binom{n-1}{k-1} + \binom{n-1}{k}", {}),
    ("Fujiwara's bound", r"|z| \le 2 \max_i \left|\frac{a_i}{a_0}\right|^{1/i} \quad \text{for every root } z \text{ of } \textstyle\sum_i a_i z^{n-i}", {}),
    ("Horner's rule", r"a_0 + a_1 x + \dots + a_n x^n = a_0 + x\big(a_1 + x(a_2 + \dots + x\, a_n)\big)", {}),
    ("Simpson's rule", r"\int_a^b f(x)\, dx \approx \frac{b - a}{6} \left( f(a) + 4 f\!\left(\tfrac{a + b}{2}\right) + f(b) \right)", {}),
    ("Metropolis rule", r"\text{accept a move with probability } \min\left(1, e^{-\Delta / T}\right)", {}),
    ("Koksma-Hlawka inequality", r"\left| \frac{1}{n} \sum_{i=1}^{n} f(x_i) - \int_{[0,1]^d} f \right| \le V(f)\, D^*_n", {}),
    ("Burnside's lemma", r"\#\{\text{orbits}\} = \frac{1}{|G|} \sum_{g \in G} \left|\{x : g x = x\}\right|", {}),
    ("Fermat's theorem", r"a^{p-1} \equiv 1 \pmod p \quad \text{for a prime } p \nmid a", {"only": {"rsa", "square-roots-mod-p"}}),
    ("Dilworth's theorem", r"\min \#\{\text{chains covering the order}\} = \max |\text{antichain}|", {}),
    ("Kőnig's theorem", r"\max |\text{matching}| = \min |\text{vertex cover}| \quad \text{in a bipartite graph}", {}),
    ("Berge's theorem", r"M \text{ is maximum} \iff \text{there is no augmenting path for } M", {}),
    ("Smith's rule", r"\min \sum_j w_j C_j: \text{ run the jobs in increasing order of } p_j / w_j", {}),
    ("Jackson's rule", r"\min \max_j (C_j - d_j): \text{ run the jobs in increasing order of } d_j", {}),
    ("Johnson's rule", r"\text{jobs with } a_i \le b_i \text{ first, by increasing } a_i; \text{ then the rest, by decreasing } b_i", {}),
    ("Dantzig's rule", r"\text{enter the variable with the largest reduced cost } \bar c_j > 0", {}),
    ("Bland's rule", r"\begin{aligned} &\text{enter the improving variable with the lowest index;} \\ &\text{break ratio-test ties by the lowest index} \end{aligned}", {}),
    ("Karp's theorem", r"\mu = \min_v \max_{0 \le k < n} \frac{D_n(v) - D_k(v)}{n - k}", {}),
    ("Yao's theorem", r"\text{quadrangle inequality} \implies \operatorname{opt}(i, j - 1) \le \operatorname{opt}(i, j) \le \operatorname{opt}(i + 1, j)", {}),
    ("Bouton's theorem", r"\text{a Nim position is lost for the player to move} \iff h_1 \oplus h_2 \oplus \dots \oplus h_k = 0", {}),
    ("Sprague-Grundy theorem", r"g(G_1 + \dots + G_k) = g(G_1) \oplus \dots \oplus g(G_k), \qquad g(x) = \operatorname{mex}\{g(y) : x \to y\}", {}),
    ("Akra-Bazzi theorem", r"\begin{aligned} T(n) &= \textstyle\sum_i a_i T(b_i n) + f(n), \quad \sum_i a_i b_i^p = 1 \\ \implies T(n) &= \Theta\Big(n^p \big(1 + \textstyle\int_1^n f(u)\, u^{-p-1}\, du\big)\Big) \end{aligned}", {}),
    ("Johnson-Lindenstrauss lemma", r"\begin{aligned} &(1 - \varepsilon) |x - y|^2 \le |A x - A y|^2 \le (1 + \varepsilon) |x - y|^2 \\ &\text{for all } n \text{ points at once, with } k = O(\log n / \varepsilon^2) \end{aligned}", {}),
    ("Bonferroni inequalities", r"\sum_{j=1}^{m} (-1)^{j+1} S_j \;\ge\; P\Big(\bigcup_i A_i\Big) \text{ for odd } m, \;\le \text{ for even } m", {}),
    ("Möbius transform", r"f(S) = \sum_{T \subseteq S} (-1)^{|S \setminus T|}\, \hat f(T), \quad \text{the inverse of } \hat f(S) = \sum_{T \subseteq S} f(T)", {}),
    ("Box-Muller transform", r"z_1 = \sqrt{-2 \ln u_1} \cos(2\pi u_2), \quad z_2 = \sqrt{-2 \ln u_1} \sin(2\pi u_2)", {}),
    ("BEST theorem", r"\operatorname{ec}(G) = t_w(G) \prod_v (\deg v - 1)!", {}),
    ("Catalan numbers", r"C_n = \frac{1}{n + 1} \binom{2n}{n}: \ 1, 1, 2, 5, 14, 42, \dots", {"skip": {"catalan-numbers"}}),
    ("Stirling numbers", r"{n \brace k} = \frac{1}{k!} \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^n", {}),
    ("Stirling number", r"{n \brace k} = \frac{1}{k!} \sum_{j=0}^{k} (-1)^j \binom{k}{j} (k - j)^n", {}),
    ("Chernoff bound", r"P\big(X \ge (1 + \delta)\mu\big) \le e^{-\mu \delta^2 / (2 + \delta)} \quad \text{for a sum of independent } [0,1] \text{ variables}", {}),
    ("Chebyshev's inequality", r"P(|X - \mu| \ge k \sigma) \le \frac{1}{k^2}", {}),
    ("law of cosines", r"c^2 = a^2 + b^2 - 2 a b \cos\gamma", {}),
    ("Karp's formula", r"\mu = \min_v \max_{0 \le k < n} \frac{D_n(v) - D_k(v)}{n - k}", {}),
]

WRAP = re.compile(r'<span class="formula"[^>]*>(.*?)</span>', re.S)
# elements whose text is never wrapped
SKIP = re.compile(r'<(a|h[1-6]|pre|code|script|style|figure|aside|button|label|select|textarea|svg|figcaption)\b[^>]*>.*?</\1>'
                  r'|<p class="reading-order">.*?</p>|<div id="demo">.*', re.S)


# words that may stand between a name and the formula it introduces: "Euler's formula $V - E + F = 2$",
# "Kummer's theorem: the exponent...", "Cayley's formula, that there are $n^{n-2}$ ..."
BRIDGE = re.compile(r"^[\s,:;(—–-]*(?:(?:that|there|are|is)\s+){0,3}[\s(]*$", re.I)
# the maths that follows must state something (a relation), not just name a number or a symbol
RELATION = re.compile(r"=|<|>|\\(?:equiv|le|ge|leq|geq|lt|gt|ne|neq|mid|approx|sim|propto|iff|implies|to)\b|≤|≥|≡")


def followed_by_formula(parts, i, end):
    """True when the text right after a phrase (from position end of parts[i]) leads straight into maths"""
    gap = parts[i][end:]
    for j in range(i + 1, len(parts)):
        p = parts[j]
        if p.startswith("$"):
            return bool(BRIDGE.match(gap)) and bool(RELATION.search(p))
        if p.startswith("<"):
            if re.match(r"</?(em|strong|b|i|span)\b", p):
                continue
            return False
        gap += p
        if not BRIDGE.match(gap):
            return False
    return False


def wrap(text, slug):
    """wrap the phrases in one stretch of prose, outside $...$ and $$...$$ and tags, unless the formula itself follows"""
    parts = re.split(r"(\$\$.*?\$\$|\$[^$]*\$|<[^>]+>)", text, flags=re.S)     # maths and tags stay as they are
    for i in range(0, len(parts), 2):
        for phrase, tex, opt in FORMULAS:
            if slug in opt.get("skip", ()) or ("only" in opt and slug not in opt["only"]):
                continue
            t = opt.get("per", {}).get(slug, tex)
            words = re.escape(phrase).replace(r"\ ", r"\s+").replace("'", "['’]")
            seg, out, pos = parts[i], [], 0
            for m in re.finditer(r"(?<![\w>])(" + words + r")(?![\w<])", seg):
                out.append(seg[pos:m.start()])
                parts_view = parts[:i] + [seg] + parts[i + 1:]
                if followed_by_formula(parts_view, i, m.end()):
                    out.append(m.group(1))
                else:
                    out.append(f'<span class="formula" tabindex="0" role="button" aria-expanded="false" '
                               f'data-formula="{html.escape(t, quote=True)}">{m.group(1)}</span>')
                pos = m.end()
            out.append(seg[pos:])
            parts[i] = "".join(out)
    return "".join(parts)


def process(h, slug):
    h = WRAP.sub(r"\1", h)
    a = h.find('<h3 id="introduction">')
    b = h.find('<h3 id="further-reading">')
    if a < 0:
        return h
    b = b if b > 0 else h.find("</article>")
    body, out, pos = h[a:b], [], 0
    for m in SKIP.finditer(body):
        out.append(wrap(body[pos:m.start()], slug)); out.append(m.group(0)); pos = m.end()
    out.append(wrap(body[pos:], slug))
    return h[:a] + "".join(out) + h[b:]


if __name__ == "__main__":
    n = 0
    for f in sorted(glob.glob(os.path.join(DOCS, "*", "index.html"))):
        slug = os.path.basename(os.path.dirname(f))
        h = open(f).read()
        new = process(h, slug)
        if new != h:
            open(f, "w").write(new)
        n += new.count('class="formula"')
    print(f"formulas: {n} named formulas wrapped")
