"""Assemble a post page from its parts, in the same layout as every other post.

page() takes the page path relative to docs/ and the core file relative to
docs/tools/; the posts' scripts in docs/tools/pages/ call it.
"""
import os
import re

TOOLS = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOCS = os.path.dirname(TOOLS)

HEAD = '''<!doctype html>
<html lang="en">
  <head>
    <meta charset="utf-8"/>
    <meta name="viewport" content="width=device-width, initial-scale=1"/>
    <title>{title}</title>
    <link rel="stylesheet" href="../style.css" />
<script>
MathJax = {{
  tex: {{
    inlineMath: [['$', '$'], ['\\\\(', '\\\\)']]
  }}
}};
</script>
<script id="MathJax-script" async
  src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-chtml.js">
</script>
  </head>
  <body>
    <div id="wrapper">
      <nav class="home"><a href="../index.html">← All posts</a></nav>
      <div id="content">
<article>
    <h1>{title}</h1>
    <div class="content">
<br />
'''

TAIL = '''
<h3 id="further-reading">Further Reading</h3>
<ul>
{further}
</ul>

    </div>
</article>
      </div>
    </div>
    <footer></footer>
  </body>
</html>
'''


def page(path, title, body, core_file, demo_js, demo_html, init_js, further):
    path, core_file = os.path.join(DOCS, path), os.path.join(TOOLS, core_file)
    core = open(core_file).read()
    core = core[core.index("// BEGIN core"):core.index("// END core") + len("// END core")]
    html = HEAD.format(title=title) + body.strip() + "\n\n" + \
        '<script>\n\n' + core + "\n\n" + demo_js.strip() + "\n\n</script>\n" + \
        demo_html.strip() + "\n<script>\n" + init_js.strip() + "\n</script>\n<br />\n" + \
        TAIL.format(further="\n".join(further))
    # every post ends up with the same section ids as the others
    assert '<h3 id="demo">Demo</h3>' in html, path
    open(path, "w").write(html)


ESC = '''function escapeHtml(s) {
    return String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
}'''
