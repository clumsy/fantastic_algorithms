# Fantastic Algorithms

[![site](https://github.com/clumsy/fantastic_algorithms/actions/workflows/site.yml/badge.svg)](https://github.com/clumsy/fantastic_algorithms/actions/workflows/site.yml)
[![website](https://img.shields.io/website?url=https%3A%2F%2Fclumsy.github.io%2Ffantastic_algorithms%2F)](https://clumsy.github.io/fantastic_algorithms/)
[![license](https://img.shields.io/badge/license-Apache%202.0-blue)](LICENSE)

### **[Read the posts at clumsy.github.io/fantastic_algorithms](https://clumsy.github.io/fantastic_algorithms/)**

Short illustrated posts on algorithms and data structures, each with an
intuition, a complexity summary and a demo that runs in the page. The
[complexity cheat sheet](https://clumsy.github.io/fantastic_algorithms/complexity.html)
collects the bounds of every post on one page.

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
edge implied by a longer path. Edit those sources, not
the generated HTML: CI regenerates the posts and fails if they differ
from the committed ones.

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
`complexity.py`, its links to `related.py` and any posts to read first to
`prereqs.py`, and run `pages.py`.

## Tests

To test the demo code of every post, its demo in headless Chrome, and the
site's links and structure:

```sh
node tests/run.js
sh tests/demos.sh
python3 tests/check_site.py
```

To check the margins of a post, the contents list on the left and the cues on the right (both shown
only when there is room), also in headless Chrome:

```sh
sh tests/toc.sh [post]
```

To preview locally:

```sh
python3 -m http.server --bind 127.0.0.1 --directory docs 8000
```

then open http://127.0.0.1:8000/.

## License

[Apache License 2.0](LICENSE).
