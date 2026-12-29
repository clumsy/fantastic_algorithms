"""Regenerate the site from its sources in docs/tools.

0. index.py writes index.html from posts.py;
1. each script in pages/ writes its post's index.html (prose, figures, demo),
   with the demo's tested code copied from cores/<post>.js;
2. sections.py inserts the Intuition and Complexity sections, and crosslinks.py
   adds links to related posts (from related.py) to each Further Reading list, and
   readpaths.py adds the reading order (from prereqs.py) under each title and writes reading-paths.html;
   margin.py writes the margin cues (from cues.py) into each post;
   formulas.py marks the named formulas in the prose (formula.js shows them on a click);
   demolabels.py draws the maths in the labels of the demos (the figures get theirs from mathlabel.py, through svg.py);
3. nav.py adds the scripts and icons;
4. cheatsheet.py writes complexity.html, finder.py find.html (yes-or-no questions that lead to a post), lookalikes.py
   lookalikes.html (pairs that are easily mixed up) and review.py review.html with its data (posts-data.js, recall-data.js);
   quiz.py quiz.html, which asks where each algorithm is used, with uses-data.js, and today.py today.html, which asks from both;
5. codehl.py colours the pseudocode, and meta.py describes every page for search engines and link previews and writes
   sitemap.xml; both come last, as they need the finished pages.

Posts without a script in pages/ are edited in place: their index.html is the source.
Usage: python3 docs/tools/pages.py [post ...]   (default: every scripted post)
"""
import os
import subprocess
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
PAGES = os.path.join(TOOLS, "pages")
HELPERS = {"mkpage.py", "graphdemo.py", "breakit.py"}

scripts = sorted(f for f in os.listdir(PAGES) if f.endswith(".py") and f not in HELPERS)
wanted = sys.argv[1:]
if wanted:
    missing = [w for w in wanted if f"{w}.py" not in scripts]
    if missing:
        sys.exit(f"no page script for: {', '.join(missing)}")
    scripts = [f"{w}.py" for w in wanted]

env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
subprocess.run([sys.executable, os.path.join(TOOLS, "index.py")], check=True, env=env)
for s in scripts:
    subprocess.run([sys.executable, os.path.join(PAGES, s)], check=True, env=env)
print(f"pages: {len(scripts)} posts regenerated")
for tool in ["sections.py", "crosslinks.py", "readpaths.py", "margin.py", "formulas.py", "demolabels.py", "nav.py", "cheatsheet.py", "finder.py", "lookalikes.py", "review.py", "quiz.py", "today.py", "codehl.py", "meta.py"]:
    subprocess.run([sys.executable, os.path.join(TOOLS, tool)], check=True, env=env)
