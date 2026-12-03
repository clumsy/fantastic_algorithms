# fantastic_algorithms

Algorithms and data structures. Implementations live on the language
branches: [`java`](../../tree/java), [`python`](../../tree/python) and
[`rust`](../../tree/rust). The `master` branch holds the posts site.

## Posts

Short illustrated posts, each with a demo that runs in the page:
https://clumsy.github.io/fantastic_algorithms/

The site is plain HTML in [`docs/`](docs/), served by GitHub Pages from
the `master` branch. Each post lives in `docs/<post>/index.html`, with its
figures in `docs/<post>/img/`.

Most posts are generated. A post with a script in
`docs/tools/pages/<post>.py` is written by that script, with its tested
demo code copied from `docs/tools/cores/<post>.js`; the other posts are
edited in place. Every post's Intuition and Complexity sections come from
`docs/tools/intuition.py` and `docs/tools/complexity.py`, and the
complexity cheat sheet (`docs/complexity.html`) from the latter. Edit those
sources, not the generated HTML: CI regenerates the posts and fails if they
differ from the committed ones.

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
`complexity.py`, and run `pages.py`, which also refreshes the
previous/next links on every post.

To test the demo code of every post, its demo in headless Chrome, and the
site's links and structure:

```sh
node tests/run.js
sh tests/demos.sh
python3 tests/check_site.py
```

To preview locally:

```sh
python3 -m http.server --bind 127.0.0.1 --directory docs 8000
```

then open http://127.0.0.1:8000/.
