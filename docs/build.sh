#!/bin/sh
# Regenerate every figure: Graphviz sources in <post>/dot/*.dot and
# Python generators in <post>/gen.py both write into <post>/img/.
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
  # transparent background so dark themes can invert the figure
  dot -Tsvg -Gbgcolor=transparent "$f" -o "$post/img/$(basename "$f" .dot).svg"
  echo "dot  $f"
done

# the complexity cheat sheet, from the Complexity section of every post
python3 tools/cheatsheet.py
