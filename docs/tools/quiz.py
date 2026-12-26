"""Write the quiz: quiz.html, which asks where each algorithm is used, and its questions in uses-data.js.

window.USES     {post: [[problem, how, [posts that are right too], [twins, ...]], ...]} from uses.py. A question may hint at a word of
                its answer's title: "times itself" at a square root. Then the other posts with that word in their titles are
                its twins, and the quiz offers one of them as well, so that the word alone doesn't give the answer away
window.NEAR     {post: [posts close to it]}, from related.py and lookalikes.py: they make good wrong answers
window.TOPICS   {post: [tags]}
"""
import html
import json
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS)
from lookalikes import PAIRS as ALIKE          # noqa: E402
from posts import POSTS                        # noqa: E402
from related import PAIRS                      # noqa: E402
from sitepage import write_file, write_page    # noqa: E402
from uses import USES                          # noqa: E402

near = {s: [] for s in USES}
for a, b in [(p["a"], p["b"]) for p in ALIKE] + [(a, b) for a, b, *_ in PAIRS]:
    for s, t in ((a, b), (b, a)):
        if t not in near[s]:
            near[s].append(t)

# what a question may say for a word of a title: (hint in the question, word in the titles)
SAYS = [(r"times itself|\^2|blocks of", r"\bsquare root"), (r"remainder|divided by|is left when", r"\bmodul"), (r"3\.14|wheel of diameter", "π"),
        (r"without dents|no dents", r"\bconvex (?!hull trick)"), (r"exclusive or", r"\bxor"), (r"\bbox\b|box-shaped", r"\brectangle"),
        (r"how much of|how large", r"\barea"), (r"grid crossings", r"\bpoint"), (r"product|\d times \d", r"\bmultipl"), (r"divisors|itself divide", r"\bprim[ae]"),
        (r"can't read|without reading|without seeing|secret votes", r"\bencrypt"), (r"from you|forge|who wrote", r"\bsignature"),
        (r"how many|how often|tally|\bcount", r"\bcount"), (r"\btree", r"\btree"), (r"\bcircles? of|\bloops?\b|round trip", r"\bcycle")]
titles = {s: html.unescape(t).lower() for s, t, _, _ in POSTS}


def question(slug, problem, how, also):
    """a question for the page, with its twins: for each word of the right title that it hints at, the other posts with that word"""
    groups = [[s for s in USES if re.search(word, titles[s])] for hint, word in SAYS if re.search(hint, problem)]
    twins = [[s for s in g if s != slug and s not in also] for g in groups if slug in g]
    twins = [g for g in twins if g]
    return [problem, how, also, twins] if twins else [problem, how, also]


dump = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
rows = lambda d: "{\n" + ",\n".join(f"{dump(s)}:{dump(v)}" for s, v in d.items()) + "\n}"
write_file("uses-data.js", "// written by tools/quiz.py\n" + "".join(f"window.{name} = {rows(d)};\n" for name, d in (
    ("USES", {s: [question(s, *u) for u in us] for s, us in USES.items()}), ("NEAR", near), ("TOPICS", {s: tags for s, _, _, tags in POSTS}))))

body = """<h1>Quiz: Which One Would You Use?</h1>
        <p>A problem, and you name the algorithm. Pick it from four, or type its name with nothing to choose from, which is harder and sticks better. What you miss comes back a few questions later, and again tomorrow; what you know, after days and then weeks.</p>
        <div id="quiz"><noscript><p>The quiz needs JavaScript.</p></noscript></div>"""
state = write_page("quiz.html", "Quiz", body, ["posts-data.js", "uses-data.js", "progress.js", "names.js", "quiz.js"])
print(f"quiz.html: {sum(map(len, USES.values()))} questions about {len(USES)} posts{state}")
