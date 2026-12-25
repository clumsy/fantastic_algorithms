"""Write the quiz: quiz.html, which asks where each algorithm is used, and its questions in uses-data.js.

window.USES     {post: [[problem, how, [posts that are right too]], ...]} from uses.py
window.NEAR     {post: [posts close to it]}, from related.py and lookalikes.py: they make good wrong answers
window.TOPICS   {post: [tags]}      window.NAMES   {post: other names to find it by}
"""
import json
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS)
from lookalikes import PAIRS as ALIKE          # noqa: E402
from posts import POSTS                        # noqa: E402
from related import PAIRS                      # noqa: E402
from sitepage import write_file, write_page    # noqa: E402
from uses import NAMES, USES                   # noqa: E402

near = {s: [] for s in USES}
for a, b in [(p["a"], p["b"]) for p in ALIKE] + [(a, b) for a, b, *_ in PAIRS]:
    for s, t in ((a, b), (b, a)):
        if t not in near[s]:
            near[s].append(t)

dump = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
rows = lambda d: "{\n" + ",\n".join(f"{dump(s)}:{dump(v)}" for s, v in d.items()) + "\n}"
write_file("uses-data.js", "// written by tools/quiz.py\n" + "".join(f"window.{name} = {rows(d)};\n" for name, d in (
    ("USES", USES), ("NEAR", near), ("TOPICS", {s: tags for s, _, _, tags in POSTS}), ("NAMES", NAMES))))

body = """<h1>Quiz: Which One Would You Use?</h1>
        <p>A problem, and you name the algorithm. Pick it from four, or type its name with nothing to choose from, which is harder and sticks better. What you miss comes back a few questions later, and again tomorrow; what you know, after days and then weeks.</p>
        <div id="quiz"><noscript><p>The quiz needs JavaScript.</p></noscript></div>"""
state = write_page("quiz.html", "Quiz", body, ["posts-data.js", "uses-data.js", "progress.js", "quiz.js"])
print(f"quiz.html: {sum(map(len, USES.values()))} questions about {len(USES)} posts{state}")
