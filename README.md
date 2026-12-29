# Fantastic Algorithms

[![site](https://github.com/clumsy/fantastic_algorithms/actions/workflows/site.yml/badge.svg)](https://github.com/clumsy/fantastic_algorithms/actions/workflows/site.yml)
[![website](https://img.shields.io/website?url=https%3A%2F%2Fclumsy.github.io%2Ffantastic_algorithms%2F)](https://clumsy.github.io/fantastic_algorithms/)
[![license](https://img.shields.io/badge/license-Apache%202.0-blue)](LICENSE)

### **[Read the posts at clumsy.github.io/fantastic_algorithms](https://clumsy.github.io/fantastic_algorithms/)**

Short illustrated posts on algorithms and data structures, each with an
intuition, a complexity summary and a demo that runs in the page. The
[complexity cheat sheet](https://clumsy.github.io/fantastic_algorithms/complexity.html)
collects the bounds of every post on one page.

Some pages around the posts help to find and to remember them:
[yes-or-no questions](https://clumsy.github.io/fantastic_algorithms/find.html)
lead from a problem to the posts that solve it,
[today's practice](https://clumsy.github.io/fantastic_algorithms/today.html)
asks ten questions a day from the two pages after it, a
[quiz](https://clumsy.github.io/fantastic_algorithms/quiz.html) asks which
algorithm solves a given problem, and the
[daily review](https://clumsy.github.io/fantastic_algorithms/review.html)
asks a few questions about what you have read,
[reading paths](https://clumsy.github.io/fantastic_algorithms/reading-paths.html)
show what to read before a post and what it leads to, and
[look-alikes](https://clumsy.github.io/fantastic_algorithms/lookalikes.html)
tell apart algorithms that are easily mixed up. What you have read is
kept in your browser only.

## How the site is built

The site is plain HTML in [`docs/`](docs/), served by GitHub Pages from
the default branch. Each post lives in `docs/<post>/index.html`, with its
figures in `docs/<post>/img/`.

Most posts are generated. A post with a script in
`docs/tools/pages/<post>.py` is written by that script, with its tested
demo code copied from `docs/tools/cores/<post>.js`; the other posts are
edited in place. Every post's Intuition and Complexity sections come from
`docs/tools/intuition.py` and `docs/tools/complexity.py`, its Check
Yourself questions from `docs/tools/recall.py`, its links to
related posts from `docs/tools/related.py`, its "Read first" and "Leads to"
line from `docs/tools/prereqs.py`, its margin cues (small pictures with a
one-line caption to help the intuition, shown beside their paragraphs by `docs/cue.js`) from
`docs/tools/cues.py`, drawn with `docs/tools/cuelib.py`, the complexity cheat sheet
(`docs/complexity.html`) from `complexity.py`, and the reading-order map
(`docs/reading-paths.html`) from `prereqs.py`, which must stay a DAG with no
edge implied by a longer path; `docs/map.js` draws the way to one post in the
browser. The questions of `docs/find.html` come from
`docs/tools/finder.py`, which must lead to every post, and the pairs of
`docs/lookalikes.html` from `docs/tools/lookalikes.py`. The review
(`docs/review.html`) takes its questions from `recall.py`; the "Where to Use
It" list of every post and the questions of the quiz (`docs/quiz.html`) come from
`docs/tools/uses/*.txt`, whose format `uses.py` explains;
`docs/progress.js` remembers in the browser what was read and picks what to
ask and to suggest. `docs/tools/meta.py`
gives every page its description for search engines and link previews, the posts'
from `posts.py`, and writes `docs/sitemap.xml`. Edit those sources, not
the generated HTML: CI regenerates the posts and fails if they differ
from the committed ones.

The labels of the figures and margin cues are stored as outlines, so they look
the same on every system: the maths typeset by MathJax, like the maths in the
text, and the words in the letters of `docs/tools/letters.json` (`letters.py`
says how to add one). `docs/tools/mathlabel.py` finds the maths in a label such
as `log2(1/eps) from 2 to 9`, and a label it can't judge says so itself with
`Tex("the $k$-th item")` or `Plain("a = b")`. Its outlines come from
`docs/tools/mathsvg.json`, so a build needs MathJax only when a label has a new
formula. The demos draw their labels as text, except for the maths and the
titles that never change, which `docs/tools/demolabels.py` fills in:

```sh
npm install --prefix /tmp/mathjax mathjax-full@3.2.2
NODE_PATH=/tmp/mathjax/node_modules docs/build.sh
```

To regenerate everything, figures included, with Graphviz and Python 3
installed:

```sh
docs/build.sh
```

or only the posts, or some of them, without the figures:

```sh
python3 docs/tools/pages.py [post ...]
```

The index (`docs/index.html`), with its tags and search, is written from
`docs/tools/posts.py`. To add a post, add it there with its title,
description and tags, add its texts to `intuition.py` and
`complexity.py`, its questions to `recall.py`, its links to `related.py`,
any posts to read first to `prereqs.py` and at least one place among the
answers of `finder.py`, and run `pages.py`.

## Tests

To test the demo code of every post, its demo in headless Chrome, and the
site's links and structure:

```sh
node tests/run.js
sh tests/demos.sh
python3 tests/check_site.py
```

To test the review, the suggestions, the reading paths and the yes-or-no
questions, first their logic and then the pages in headless Chrome:

```sh
node tests/progress.js
node tests/quiz.js
node tests/today.js
node tests/map.js
python3 tests/pages.py
```

To check the margins of a post, the contents list on the left and the cues on the right (both shown
only when there is room), its page colours and its formula boxes, also in headless Chrome:

```sh
sh tests/toc.sh [post]
sh tests/reader.sh [post]
sh tests/formula.sh [post]
```

CI runs all of these on every push.

To check that posts fit a phone, with no formula cut off and no page that scrolls sideways
(`docs/mathjax.js` breaks long formulas into lines there):

```sh
python3 tests/phone.py [post ...]
```

To preview locally:

```sh
python3 -m http.server --bind 127.0.0.1 --directory docs 8000
```

then open http://127.0.0.1:8000/.

## License

[Apache License 2.0](LICENSE).
