"""Write the daily review: review.html, and the data that the pages around the posts read in the browser.

posts-data.js   window.POSTS: the posts' order, titles, other names, posts to read first and number of questions, for
                progress.js (the index), review.js, names.js and map.js
recall-data.js  window.RECALL: the questions and answers of recall.py, for review.js only
"""
import html
import json
import os
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS)
from posts import POSTS                        # noqa: E402
from prereqs import PREREQS                    # noqa: E402
from recall import RECALL                      # noqa: E402
from sitepage import write_file, write_page    # noqa: E402
from uses import NAMES                         # noqa: E402

order = [s for s, *_ in POSTS]
if set(order) != set(RECALL):
    sys.exit(f"recall.py and posts.py disagree on: {sorted(set(order) ^ set(RECALL))}")
before = {}
for post, first, _ in PREREQS:
    before.setdefault(post, []).append(first)

dump = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))
note = "// written by tools/review.py\n"
write_file("posts-data.js", note + "window.POSTS = " + dump({
    "order": order,
    "titles": {s: html.unescape(t) for s, t, _, _ in POSTS},
    "names": NAMES,
    "before": {s: sorted(before[s], key=order.index) for s in order if s in before},
    "questions": {s: len(RECALL[s][1]) for s in order},
}) + ";\n")
write_file("recall-data.js", note + "window.RECALL = {\n" + ",\n".join(
    f"{dump(s)}:{dump([list(q) for q in RECALL[s][1]])}" for s in order) + "\n};\n")

body = """<h1>Daily Review</h1>
        <p>Five questions a day, from the posts you have read. What you knew comes back after a few days, then after a few weeks, and what you had forgotten comes back tomorrow. Remembering something just before it slips away is what makes it stay.</p>
        <div id="review"><noscript><p>The review needs JavaScript.</p></noscript></div>
        <div id="review-data" hidden>
        <h3>Your progress</h3>
        <p id="review-known"></p>
        <p>It is kept in this browser and sent nowhere. Some browsers delete such data when you haven't visited a site for a while (Safari after a week), so save a copy now and then. You can also load it on another device.</p>
        <p class="choices"><button type="button" id="save-progress">Save a copy</button> <label class="button">Load a copy<input type="file" id="load-progress" accept="application/json,.json"/></label> <button type="button" id="forget-progress">Forget everything</button></p>
        <p id="review-message" aria-live="polite"></p>
        </div>"""
state = write_page("review.html", "Daily Review", body, ["posts-data.js", "recall-data.js", "progress.js", "review.js"])
print(f"review.html: {sum(len(RECALL[s][1]) for s in order)} questions{state}")
