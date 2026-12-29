// Loads MathJax for every page: inline maths between $...$ or \(...\), drawn as SVG on Windows and with MathJax's
// web fonts (CHTML) elsewhere. A renderer picked in MathJax's own menu (Math Settings, Math Renderer) still wins.
// A page may set window.MathJax first to add options of its own (the index does).
(function () {
    // To the browser a formula is a picture, and a line may end on either side of one. So a full stop, a comma or "-th" after
    // a formula could begin the next line, and a bracket before it could end the last one. This ties them to the formula.
    function tie(math) {
        var at = math.typesetRoot;
        if (!at || math.display || !at.parentNode) return;
        while (/^(A|B|EM|I|SPAN|STRONG)$/.test(at.parentNode.nodeName) && at.parentNode.childNodes.length === 1) at = at.parentNode;
        if (at.parentNode.className === 'tied') return;
        var before = at.previousSibling, after = at.nextSibling;
        var open = before && before.nodeType === 3 && /[(\["\u201c\u2018]$/.test(before.data);
        var close = after && after.nodeType === 3 ? /^[^\s-]{0,5}(?:-(?:[a-z]{1,5}(?![a-z-]))?)?/.exec(after.data)[0].length : 0;
        if (!open && !close) return;
        var span = document.createElement('span');
        span.className = 'tied';
        at.parentNode.insertBefore(span, at);
        if (open) span.appendChild(before.splitText(before.length - 1));
        span.appendChild(at);
        if (close) { after.splitText(close); span.appendChild(after); }
    }

    // ---- a formula that is wider than its column, as on a phone: it is shrunk a little, or folded into several lines
    // MathJax 3 draws a formula as one long row of parts. fit() makes a copy of a row that is too long, broken where a reader would
    // break it (before = or + if it stands alone, after it in the text, outside brackets if possible), and hides the row itself.
    // Only for MathJax's web fonts (CHTML), which is what phones get; an SVG formula scrolls sideways as before.
    var CLOSING = /^(29|5D|7D|2309|230B|27E9)$/, SMALLEST = 0.85, INDENT = 1.2, fitted = new WeakMap(), planned = false;

    function codes(e) {
        return (e.nodeName === 'MJX-C' ? [e] : Array.from(e.querySelectorAll('mjx-c'))).map(function (c) { return (/mjx-c([0-9A-F]+)/.exec(c.className) || [])[1]; });
    }

    // the elements of a row, with what is between \left( and \right) and the digits of a very long number as elements of their own
    function flat(row, out) {
        Array.from(row.children).forEach(function (e) {
            var inner = e.nodeName === 'MJX-MROW' ? 'mrow' : e.nodeName === 'MJX-MN' && e.children.length > 12 ? 'mn' : '', at = out.length;
            if (e.nodeName === 'MJX-TSTRUT') return;
            if (!inner || !e.children.length) { out.push({ e: e, space: e.getAttribute('space') }); return; }
            flat(e, out);
            out[at].space = e.getAttribute('space') || out[at].space;
            if (inner === 'mrow' && out.length > at + 1) { out[at].opens = true; out[out.length - 1].closes = true; }
        });
        return out;
    }

    // the parts of a row, each with its place, and how bad a break before it is: 0 at a wide space, 0.5 after a comma or colon,
    // 1 at a relation, 2 at + or -, 8 inside a product, 10 more inside each pair of brackets, 40 inside a number; none where a line can't end
    function read(row) {
        while (row.children.length === 1 && /^MJX-(MROW|MSTYLE|TEXATOM)$/.test(row.firstElementChild.nodeName)) row = row.firstElementChild;
        var depth = 0, bar = false, last = 'open', parts = [];
        flat(row, []).forEach(function (item) {
            var e = item.e, c = codes(e), one = c.length === 1 || (/^MJX-MSU/.test(e.nodeName) && CLOSING.test(c[0])) ? c[0] : '', space = item.space, box = e.getBoundingClientRect(), style = getComputedStyle(e);
            var blank = one === 'A0' || (!c.length && /MSPACE/.test(e.innerHTML.toUpperCase() + e.nodeName)), gap = blank && box.width > 0.35 * parseFloat(style.fontSize);
            var closes = item.closes || CLOSING.test(one) || (one === '7C' && bar);
            var sign = (e.nodeName === 'MJX-MO' || /^(REL|BIN)$/.test(e.getAttribute('texclass'))) && (space === '3' || space === '4') && !/open|sign|comma/.test(last);
            var opens = item.opens || /^(28|5B|7B|2308|230A|27E8)$/.test(one) || (one === '7C' && !closes);
            if (one === '3A') sign = false;                 // a line may end after a colon, not before it
            if (closes) { depth = Math.max(0, depth - 1); if (one === '7C') bar = false; }
            var cost = last === 'gap' ? 0 : sign ? (/^(22C5|D7|2217)$/.test(one) ? 8 : space === '4' && c[0] !== '6D' ? 1 : 2) + 10 * depth :
                last === 'comma' ? 0.5 + 10 * depth : last === 'digits' ? 40 : last === 'closed' && one === '28' ? 8 + 10 * depth : null;
            parts.push({ e: e, space: space, left: box.left, right: box.right, blank: blank, gap: gap, sign: sign, cost: parts.length && !closes && !blank ? cost : null });
            if (blank && !gap) return;
            if (opens) { depth++; if (one === '7C') bar = true; }
            last = gap ? 'gap' : opens ? 'open' : sign ? 'sign' : /^(2C|3A|3B)$/.test(one) ? (e.nodeName === 'MJX-MO' ? 'comma' : 'digits') : one === '29' ? 'closed' : 'other';
        });
        return parts;
    }

    // the best lines for a formula on its own: few of them, broken at good places, none very short, and one with a wide space in it
    // only if it begins and ends at such a space or at an end of the formula. [[first part, last part], ...] or null
    function lines(parts, width, indent) {
        var n = parts.length, best = [{ cost: 0 }];
        for (var end = 1; end <= n; end++) {
            best[end] = null;
            if (end < n && parts[end].cost === null) continue;
            var stop = end - 1;
            while (stop && parts[stop].blank) stop--;
            for (var from = 0; from < end; from++) {
                if (!best[from] || (from && parts[from].cost === null)) continue;
                var free = width - (parts[stop].right - parts[from].left) - (from && parts[from].cost ? indent : 0);
                if (free < 0) continue;
                var cost = best[from].cost + (from ? 5 + parts[from].cost : 0) + free * free / width / width + (free > 0.75 * width ? 3 : 0);
                if (((from && parts[from].cost) || (end < n && parts[end].cost)) && parts.slice(from, stop).some(function (p) { return p.gap; })) cost += 8;
                if (!best[end] || cost < best[end].cost) best[end] = { cost: cost, from: from, stop: stop };
            }
        }
        if (!best[n]) return null;
        for (var found = [], at = n; at; at = best[at].from) found.unshift([best[at].from, best[at].stop]);
        return found;
    }

    // the pieces of a formula in the text, between which a line may end: cut at the best kind of place, and those still too long at the next best
    function pieces(parts, width) {
        var cuts = parts.map(function (p, k) { return { at: p.sign ? k + 1 : k, cost: p.cost }; }).filter(function (c) { return c.cost !== null && c.at < parts.length; });
        var kinds = Array.from(new Set(cuts.map(function (c) { return c.cost; }))).sort(function (a, b) { return a - b; });
        return kinds.reduce(function (found, kind) {
            return [].concat.apply([], found.map(function (f) {
                if (parts[f[1]].right - parts[f[0]].left <= width) return [f];
                var at = cuts.filter(function (c) { return c.cost === kind && c.at > f[0] && c.at <= f[1]; }).map(function (c) { return c.at; });
                return [f[0]].concat(at).map(function (from, k) { return [from, k < at.length ? at[k] - 1 : f[1]]; });
            }));
        }, [[0, parts.length - 1]]);
    }

    function column(e) {                    // the block a formula stands in, and the width that it has for text
        while (getComputedStyle(e).display === 'inline') e = e.parentElement;
        var s = getComputedStyle(e);
        return e.clientWidth - parseFloat(s.paddingLeft) - parseFloat(s.paddingRight);
    }

    function fit() {
        planned = false;
        var phone = matchMedia('(max-width: 600px)').matches;
        var todo = Array.from(document.querySelectorAll('mjx-container[jax="CHTML"]')).filter(function (box) {
            if (box.closest('td, th, pre, svg') || !box.getClientRects().length) return false;
            var display = box.getAttribute('display') === 'true', width = display ? box.clientWidth : column(box.parentElement), size = getComputedStyle(box).fontSize;
            var before = fitted.get(box), now = [width, size, phone].join();
            fitted.set(box, now);
            return before !== now && width > 0;
        });
        todo.forEach(function (box) { if (box.classList.contains('folded')) { box.classList.remove('folded'); box.querySelectorAll('.fold').forEach(function (e) { e.remove(); }); } });
        todo.map(function (box) {           // first measure all of them, then change them
            var math = box.querySelector('mjx-math'), display = box.getAttribute('display') === 'true', label = box.querySelector('mjx-labels mjx-mtd');
            var row = label ? math.querySelector('mjx-mlabeledtr > mjx-mtd') : math;
            if (!row || (label && !phone)) return null;                 // a wide window has a margin for the number
            var em = parseFloat(getComputedStyle(box).fontSize), first = row.firstElementChild, last = row.lastElementChild;
            var width = (display ? box.clientWidth : column(box.parentElement)) - (label ? label.getBoundingClientRect().width + 0.5 * em : 0);
            var long = first ? last.getBoundingClientRect().right - first.getBoundingClientRect().left : 0, scale = 1, found = null;
            if (long <= width + 0.5 && !(label && box.scrollWidth > box.clientWidth + 1)) return null;     // a number takes room on both sides
            var parts = read(row);
            if (!parts.length) return null;
            if (!display) found = pieces(parts, width - 0.3 * em);
            else if (long * 0.92 <= width) { scale = Math.min(1, width / long); found = [[0, parts.length - 1]]; }
            else [1, 0.92, SMALLEST].some(function (s) { scale = s; found = lines(parts, width / s, INDENT * em); return found; });
            if (display && !found && long * 0.8 <= width) { scale = width / long; found = [[0, parts.length - 1]]; }        // a table or a fraction
            return found && { box: box, math: math, parts: parts, found: found, scale: scale, display: display, label: label };
        }).filter(Boolean).forEach(function (f) {
            var copy = f.math.cloneNode(false);
            copy.removeAttribute('width');
            copy.classList.add('fold');
            if (f.scale < 1) copy.style.fontSize = Math.floor(f.scale * 1000) / 10 + '%';
            f.found.forEach(function (range, k) {
                var line = document.createElement('span');
                line.className = !f.display ? 'piece' : k && f.parts[range[0]].cost ? 'line more' : 'line';
                for (var i = range[0]; i <= range[1]; i++) {
                    var part = line.appendChild(f.parts[i].e.cloneNode(true)), space = f.parts[i].space;
                    if (i === range[0]) part.removeAttribute('space');      // no space at the beginning of a line
                    else if (space) part.setAttribute('space', space);
                }
                var next = f.found[k + 1] && f.parts[f.found[k + 1][0]].space;
                if (!f.display && next) line.style.marginRight = { 2: 0.167, 3: 0.222, 4: 0.278 }[next] + 'em';
                if (k && !f.display) {
                    var cut = copy.appendChild(document.createElement('span'));
                    cut.className = 'cut';
                    cut.textContent = '\u200b';           // a space without width; Safari ignores a <wbr> here
                }
                copy.appendChild(line);
            });
            f.box.appendChild(copy);
            if (f.label) {
                var number = f.math.cloneNode(false);
                number.removeAttribute('width');
                number.classList.add('fold', 'number');
                Array.from(f.label.children).forEach(function (e) { if (e.nodeName !== 'MJX-TSTRUT') number.appendChild(e.cloneNode(true)); });
                f.box.appendChild(number);
            }
            f.box.classList.add('folded');
        });
        if (todo.length) document.dispatchEvent(new Event('readerchange'));         // the margins have to be placed again
    }

    function plan() {                       // soon, once for all formulas, and with the web fonts there: without them all widths are wrong
        if (planned) return;
        planned = true;
        document.fonts.ready.then(function () { setTimeout(fit, 0); });          // no animation frame: a tab in the background gets none
    }

    function watch() {                      // turning the phone, larger text, an answer that is opened, a font that comes late
        if (watch.on) return;
        watch.on = true;
        new ResizeObserver(plan).observe(document.querySelector('article') || document.body);
        document.fonts.addEventListener('loadingdone', function () { fitted = new WeakMap(); plan(); });
    }

    window.MathJax = Object.assign({
        tex: { inlineMath: [['$', '$'], ['\\(', '\\)']] },
        options: { renderActions: {        // both after the formula is in the page (200)
            tie: [250, function (doc) { Array.from(doc.math).forEach(function (math) { tie(math); }); }, tie],
            fit: [260, function () { watch(); plan(); }, function () { plan(); }]
        } }
    }, window.MathJax);
    var script = document.createElement('script');
    script.id = 'MathJax-script';
    script.async = true;
    script.src = 'https://cdn.jsdelivr.net/npm/mathjax@3/es5/' + (/Windows/.test(navigator.userAgent) ? 'tex-svg.js' : 'tex-chtml.js');
    document.head.appendChild(script);
})();
