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

To regenerate the figures after editing a figure source
(`docs/<post>/dot/*.dot` or `docs/<post>/gen.py`), with Graphviz and
Python 3 installed:

```sh
docs/build.sh
```

After adding a post to the list in `docs/index.html`, refresh the
previous/next links on every post:

```sh
python3 docs/tools/nav.py
```

To preview locally:

```sh
python3 -m http.server --bind 127.0.0.1 --directory docs 8000
```

then open http://127.0.0.1:8000/.
