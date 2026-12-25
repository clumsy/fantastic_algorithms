#!/bin/sh
# Regenerate every figure: Graphviz sources in <post>/dot/*.dot and
# Python generators in <post>/gen.py both write into <post>/img/.
# Then regenerate the posts that have a script in tools/pages/.
set -e
cd "$(dirname "$0")"

# generators first: some of them write the .dot sources rendered below
for g in */gen.py; do
  [ -e "$g" ] || continue
  post=$(dirname "$g")
  mkdir -p "$post/img"
  (cd "$post" && python3 gen.py)
  echo "gen  $g"
done

for f in */dot/*.dot; do
  [ -e "$f" ] || continue
  post=${f%%/*}
  mkdir -p "$post/img"
  # transparent background so dark themes can invert the figure; mathlabel.py draws the labels as outlines
  dot -Tsvg -Gbgcolor=transparent "$f" -o "$post/img/$(basename "$f" .dot).svg"
  PYTHONDONTWRITEBYTECODE=1 python3 tools/mathlabel.py "$post/img/$(basename "$f" .dot).svg"
  echo "dot  $f"
done

# the posts from their sources in tools/ (after the figures: some pages size
# their figures from the SVGs), then the shared sections, pager and cheat sheet
PYTHONDONTWRITEBYTECODE=1 python3 tools/pages.py

# light highlighting of the pseudocode blocks, after the pages that write them
PYTHONDONTWRITEBYTECODE=1 python3 tools/codehl.py
