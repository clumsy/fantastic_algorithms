"""Write today.html, the daily practice: questions of the daily review (review.py) and of the quiz (quiz.py) in one session,
and a post to read. today.js picks them in the browser, from what the reader has read, known and missed."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sitepage import write_page    # noqa: E402

body = """<h1>Today's Practice</h1>
        <p>Ten questions, then a post to read. What you missed comes first, then what is due again, then something new about what you have read and about your weakest topics.</p>
        <div id="practice"><noscript><p>The practice needs JavaScript.</p></noscript></div>
        <p class="left">Only the <a href="quiz.html">quiz →</a> · Only the <a href="review.html">daily review →</a> · Your <a href="reading-paths.html">reading map →</a> · <a href="review.html#review-data">Save or load your progress →</a></p>"""
state = write_page("today.html", "Today's Practice", body, ["posts-data.js", "recall-data.js", "uses-data.js", "progress.js", "review.js", "names.js", "quiz.js", "today.js"])
print(f"today.html: written{state}")
