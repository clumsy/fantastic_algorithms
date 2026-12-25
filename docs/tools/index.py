"""Write docs/index.html from posts.py: the list of posts with their tags, a
search box and a tag filter. The filter state lives in the URL (#tag=graphs),
so a filtered list can be linked and the back button works.
"""
import html
import os
import re
import sys
from collections import Counter

TOOLS = os.path.dirname(os.path.abspath(__file__))
DOCS = os.path.dirname(TOOLS)
sys.path.insert(0, TOOLS)
from posts import POSTS  # noqa: E402

slugs = [p[0] for p in POSTS]
if len(slugs) != len(set(slugs)):
    sys.exit("posts.py lists a post twice")
for slug, title, desc, tags in POSTS:
    if not tags or any(t != t.strip().lower() or "|" in t for t in tags):
        sys.exit(f"{slug}: tags must be plain lower-case words, at least one")
    if not (os.path.exists(os.path.join(DOCS, slug, "index.html")) or os.path.exists(os.path.join(TOOLS, "pages", slug + ".py"))):
        sys.exit(f"{slug}: no docs/{slug}/index.html and no tools/pages/{slug}.py to write it")

counts = Counter(t for p in POSTS for t in p[3])
tag_id = lambda t: t.replace(" ", "-")


def tag_link(t, extra=""):
    return f'<a href="#tag={tag_id(t)}" data-tag="{tag_id(t)}"{extra}>{html.escape(t)}</a>'


def plain(t):
    """a description's $TeX$ maths as plain words for the search box, which runs before MathJax typesets"""
    def one(m):
        x = re.sub(r"\\(?:binom)\{([^}]*)\}\{([^}]*)\}", r"C(\1, \2)", m.group(1))
        x = re.sub(r"\\[a-zA-Z]+\s*", lambda v: {"\\log": "log ", "\\sqrt": "sqrt "}.get(v.group(0).strip(), " "), x)
        return re.sub(r"[{}^_]", "", x)
    return re.sub(r"\s+", " ", re.sub(r"\$([^$]+)\$", one, t)).strip()


def tex_spans(t):
    """each $TeX$ in a span that stays invisible, keeping its place, until MathJax has typeset the page, so the
    raw TeX never shows; style.css shows the spans once <html> has the class mj-ready (or after a few seconds)"""
    return re.sub(r"(\$[^$]+\$)", r'<span class="tex">\1</span>', t)


items = []
for slug, title, desc, tags in POSTS:
    items.append(f'          <li><a href="{slug}/index.html">{title}</a>\n'
                 f'            <p class="desc" data-search="{html.escape((title + " " + plain(desc) + " " + " ".join(tags)).lower(), quote=True)}">{tex_spans(desc)}</p>\n'
                 f'            <p class="tags">{" ".join(tag_link(t) for t in tags)}</p></li>')
chips = " ".join(tag_link(t, f' title="{counts[t]} posts"') for t in sorted(counts))

out = f"""<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8"/>
    <meta name="viewport" content="width=device-width, initial-scale=1"/>
    <title>Fantastic Algorithms</title>
    <link rel="stylesheet" href="style.css" />
    <link rel="icon" href="favicon.svg" type="image/svg+xml" />
    <link rel="icon" href="favicon.png" type="image/png" sizes="64x64" />
    <link rel="apple-touch-icon" href="apple-touch-icon.png" />
    <script src="theme.js"></script>
    <script>
      MathJax = {{ startup: {{ pageReady: function () {{ return MathJax.startup.defaultPageReady().then(function () {{ document.documentElement.classList.add('mj-ready'); }}); }} }} }};
      setTimeout(function () {{ document.documentElement.classList.add('mj-ready'); }}, 4000);   // without MathJax, show the TeX
    </script>
    <script src="mathjax.js"></script>
    <script src="posts-data.js"></script>
    <script src="progress.js"></script>
  </head>
  <body>
    <div id="wrapper">
      <nav class="home"><span></span></nav>
      <div id="content">
        <h1>Fantastic Algorithms</h1>
        <p>Short, illustrated posts on algorithms and data structures, each with a demo you can run in the page.</p>
        <p class="choices practice"><a class="button" href="today.html">Today's practice →</a> <span id="practice-left"></span></p>
        <p class="site-links"><a href="find.html">Which algorithm do I need? →</a> · <a href="quiz.html">Quiz →</a> · <a href="reading-paths.html">Reading paths →</a> · <a href="lookalikes.html">Look-alikes →</a> · <a href="complexity.html">Complexity cheat sheet →</a> · <a href="#" id="random-post">Random post →</a></p>
        <p id="today" hidden></p>
        <div id="filter">
          <input type="search" id="search" placeholder="Search the posts" aria-label="Search the posts" autocomplete="off" />
          <p class="tag-filter"><a href="#" data-tag="" class="current">all</a> {chips}</p>
          <p id="shown" aria-live="polite"></p>
        </div>
        <ul id="posts">
{chr(10).join(items)}
        </ul>
      </div>
    </div>
    <script>
      document.getElementById('random-post').addEventListener('click', function (ev) {{
        ev.preventDefault();
        var links = [].filter.call(document.querySelectorAll('#posts li'), function (li) {{ return !li.hidden; }})
          .map(function (li) {{ return li.querySelector('a'); }});
        if (links.length) window.location.href = links[Math.floor(Math.random() * links.length)].href;
      }});
      // filter by tag (#tag=... in the URL) and by the words in the search box
      (function () {{
        var search = document.getElementById('search'), shown = document.getElementById('shown');
        var posts = [].slice.call(document.querySelectorAll('#posts li'));
        var text = posts.map(function (li) {{ return li.querySelector('[data-search]').getAttribute('data-search'); }});
        function currentTag() {{ var m = /^#tag=([\\w-]+)$/.exec(window.location.hash); return m ? m[1] : ''; }}
        function update() {{
          var tag = currentTag(), words = search.value.toLowerCase().split(/\\s+/).filter(Boolean), n = 0;
          posts.forEach(function (li, i) {{
            var ok = (!tag || li.querySelector('.tags [data-tag="' + tag + '"]')) &&
                     words.every(function (w) {{ return text[i].indexOf(w) !== -1; }});
            li.hidden = !ok;
            if (ok) n++;
          }});
          [].forEach.call(document.querySelectorAll('.tag-filter a, .tags a'), function (a) {{
            a.classList.toggle('current', a.getAttribute('data-tag') === tag);
          }});
          shown.textContent = n === posts.length ? posts.length + ' posts' : n + ' of ' + posts.length + ' posts';
        }}
        document.querySelector('.tag-filter [data-tag=""]').addEventListener('click', function (ev) {{
          ev.preventDefault();
          history.pushState(null, '', window.location.pathname + window.location.search);
          update();
        }});
        search.addEventListener('input', update);
        window.addEventListener('hashchange', update);
        window.addEventListener('popstate', update);
        update();
      }})();
    </script>
  </body>
</html>
"""
path = os.path.join(DOCS, "index.html")
old = open(path).read() if os.path.exists(path) else None
if old != out:
    open(path, "w").write(out)
print(f"index.html: {len(POSTS)} posts, {len(counts)} tags" + ("" if old != out else " (unchanged)"))
