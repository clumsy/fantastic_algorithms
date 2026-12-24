// Typesets TeX for the figures with MathJax, the version the pages load, so that maths looks the same in both.
// mathlabel.py starts it for formulas that are not in its cache (mathsvg.json): one JSON string of TeX per line in, one
// JSON object per line out: {w: width, parts: [[glyph, x, y, scale] or [x, y, width, height] for
// a bar, ...], glyphs: {glyph: outline}}, in thousandths of an em, y upwards from the baseline.
// Needs MathJax only then:   npm install --prefix /tmp/mathjax mathjax-full@3.2.2
//                            NODE_PATH=/tmp/mathjax/node_modules sh docs/build.sh
'use strict';
const { mathjax } = require('mathjax-full/js/mathjax.js');
const { TeX } = require('mathjax-full/js/input/tex.js');
const { SVG } = require('mathjax-full/js/output/svg.js');
const { liteAdaptor } = require('mathjax-full/js/adaptors/liteAdaptor.js');
const { RegisterHTMLHandler } = require('mathjax-full/js/handlers/html.js');
const { AllPackages } = require('mathjax-full/js/input/tex/AllPackages.js');

const adaptor = liteAdaptor();
RegisterHTMLHandler(adaptor);
const doc = mathjax.document('', { InputJax: new TeX({ packages: AllPackages.filter(p => p !== 'bussproofs') }), OutputJax: new SVG({ fontCache: 'local' }) });

function typeset(tex) {
    const svg = adaptor.firstChild(doc.convert(tex, { display: false, em: 16, ex: 7 }));
    const glyphs = {}, parts = [], near = v => Math.round(v * 1000) / 1000;
    const id = href => href.replace(/^#?MJX-\d+-/, ''), num = (n, a) => Number(adaptor.getAttribute(n, a) || 0);
    // walk the tree, keeping the current offset and scale (MathJax only translates and scales uniformly)
    (function walk(node, x, y, k) {
        const kind = adaptor.kind(node);
        if (kind === '#text' || kind === '#comment' || kind === 'title') return;
        if (adaptor.getAttribute(node, 'data-mml-node') === 'merror') throw new Error(adaptor.getAttribute(node, 'data-mjx-error') || adaptor.textContent(node));
        for (const m of (adaptor.getAttribute(node, 'transform') || '').matchAll(/(translate|scale)\(([^)]*)\)/g)) {
            const [a, b] = m[2].split(/[\s,]+/).map(Number);
            if (m[1] === 'translate') { x += k * a; y += k * (b || 0); }
            else if (b === undefined || b === a) k *= a;
            else if (!(a === 1 && b === -1)) throw new Error('unexpected ' + m[0]);        // the outer flip, y downwards
        }
        if (kind === 'defs') { for (const p of adaptor.childNodes(node)) glyphs[id(adaptor.getAttribute(p, 'id'))] = adaptor.getAttribute(p, 'd'); return; }
        if (kind === 'use') parts.push([id(adaptor.getAttribute(node, 'xlink:href')), near(x), near(y), near(k)]);
        else if (kind === 'rect') {
            const w = num(node, 'width'), h = num(node, 'height');
            if (w && h) parts.push([x + k * num(node, 'x'), y + k * num(node, 'y'), k * w, k * h].map(near));
        }
        else if (kind === 'text') throw new Error('no glyph for ' + JSON.stringify(adaptor.textContent(node)));
        else if (kind === 'svg' && node !== svg) throw new Error('a stretched delimiter: use a fixed size');
        for (const c of adaptor.childNodes(node)) walk(c, x, y, k);
    })(svg, 0, 0, 1);
    return { w: Math.round(adaptor.getAttribute(svg, 'viewBox').split(' ')[2]), parts, glyphs };
}

require('readline').createInterface({ input: process.stdin }).on('line', line => {
    let out;
    try { out = typeset(JSON.parse(line)); } catch (e) { out = { error: String(e.message || e) }; }
    process.stdout.write(JSON.stringify(out) + '\n');
});
