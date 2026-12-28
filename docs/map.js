// The reading paths (reading-paths.html), one post at a time: #post in the address shows what to read before that post, drawn
// from top to bottom, and what it leads to. Below, every post by topic, and the whole map, which readpaths.py has drawn.
// A box at every post marks it as known, and those that this makes ready to read stand out. progress.js keeps the marks.
(function () {
    // BEGIN core
    var MOST = 4, WIDE = 170, NARROW = 104, GAP = 12, LANE = 14, DROP = 38, LINE = 15, PAD = 8;

    // lines of at most width letters; a word that is longer than that may break after its hyphens
    function wrap(text, width) {
        var lines = [], cur = '';
        text.split(' ').forEach(function (word) {
            (word.length > width ? word.match(/[^-]*-|[^-]+$/g) : [word]).forEach(function (w, i) {
                var gap = cur && !i ? ' ' : '';
                if (cur && (cur + gap + w).length > width) { lines.push(cur); cur = w; } else cur += gap + w;
            });
        });
        return lines.concat(cur);
    }

    // the drawing of a post and of everything to read before it. members: these posts; before: {post: [posts to read first]}.
    // Every post stands above all those that build on it, at most MOST in a row and fewer when the width is small, so that the
    // drawing always fits. An arrow that skips rows passes them in a lane of its own, which all arrows from one post share.
    // Returns {width, height, boxes: {post: {x, y, w, h, lines}}, arrows: [{from, to, d, x, y}]}
    function layout(slug, members, titles, before, width) {
        var needs = {}, after = {}, rows, row, size;
        members.forEach(function (s) { after[s] = []; });
        members.forEach(function (s) { needs[s] = (before[s] || []).slice(); needs[s].forEach(function (f) { after[f].push(s); }); });
        var chain = {};
        function above(s) { return s in chain ? chain[s] : chain[s] = needs[s].reduce(function (m, f) { return Math.max(m, 1 + above(f)); }, 0); }

        // rows from the bottom up: each post as low as it can be, those with the longest path above them first
        function fill(most) {
            var open = members.slice();
            rows = [];
            row = {};
            while (open.length) {
                var can = open.filter(function (s) { return after[s].every(function (t) { return t in row; }); });
                can.sort(function (a, b) { return above(b) - above(a) || members.indexOf(a) - members.indexOf(b); });
                var s = can[0], r = after[s].reduce(function (m, t) { return Math.max(m, row[t] + 1); }, 0);
                while (rows[r] && rows[r].length >= most) r++;
                (rows[r] = rows[r] || []).push(s);
                row[s] = r;
                open.splice(open.indexOf(s), 1);
            }
        }
        // the links between neighbouring rows, [upper, lower], with lanes where an arrow passes a row
        var links;
        function lane(s, r) { return r === row[s] ? s : s + '|' + r; }
        function lanes() {
            links = rows.map(function () { return []; });            // links[r]: from row r + 1 down to row r
            members.forEach(function (s) {
                var last = after[s].reduce(function (m, t) { return Math.min(m, row[t] + 1); }, row[s]);
                for (var r = row[s] - 1; r >= last; r--) { rows[r].push(lane(s, r)); links[r].push([lane(s, r + 1), lane(s, r)]); }
                after[s].forEach(function (t) { links[row[t]].push([lane(s, row[t] + 1), t]); });
            });
        }
        function isLane(v) { return v.indexOf('|') !== -1; }
        for (var most = MOST; ; most--) {
            fill(most);
            lanes();
            size = rows.reduce(function (m, list) {
                var n = list.filter(isLane).length;
                return Math.min(m, Math.floor((width - (list.length - 1) * GAP - n * LANE) / (list.length - n)));
            }, WIDE);
            if (size >= NARROW || most === 1) break;
        }

        // the order within the rows: swap two neighbours in a row while that leaves fewer crossings, or as many but shorter arrows
        function cost() {
            var crossings = 0, slant = 0;
            links.forEach(function (list, r) {
                var up = rows[r + 1], low = rows[r];
                var at = list.map(function (l) { return [up.indexOf(l[0]), low.indexOf(l[1])]; });
                at.forEach(function (a, i) {
                    slant += Math.abs((a[0] + 0.5) / up.length - (a[1] + 0.5) / low.length);
                    for (var j = 0; j < i; j++) if ((a[0] - at[j][0]) * (a[1] - at[j][1]) < 0) crossings++;
                });
            });
            return crossings * 100 + slant;
        }
        var best = cost();
        for (var better = true; better;) {
            better = false;
            rows.forEach(function (list) {
                for (var i = 0; i < list.length; i++) for (var j = i + 1; j < list.length; j++) {
                    var v = list[i];
                    list[i] = list[j]; list[j] = v;
                    var c = cost();
                    if (c < best - 1e-9) { best = c; better = true; } else { list[j] = list[i]; list[i] = v; }
                }
            });
        }

        // across: every post is drawn to the middle of its neighbours, as far as the others in its row and the width allow
        var mid = {}, near = {};
        function wide(v) { return isLane(v) ? LANE : size; }
        links.forEach(function (list) { list.forEach(function (l) { (near[l[0]] = near[l[0]] || []).push(l[1]); (near[l[1]] = near[l[1]] || []).push(l[0]); }); });
        function place(list, want) {
            var left = [], right = [], i, step = function (i) { return (wide(list[i]) + wide(list[i + 1])) / 2 + GAP; };
            for (i = 0; i < list.length; i++) left[i] = i ? Math.max(want[i], left[i - 1] + step(i - 1)) : want[i];
            for (i = list.length - 1; i >= 0; i--) right[i] = i < list.length - 1 ? Math.min(want[i], right[i + 1] - step(i)) : want[i];
            var x = list.map(function (_, i) { return (left[i] + right[i]) / 2; });
            for (i = 0; i < x.length; i++) x[i] = Math.max(x[i], i ? x[i - 1] + step(i - 1) : wide(list[0]) / 2);
            for (i = x.length - 1; i >= 0; i--) x[i] = Math.min(x[i], i < x.length - 1 ? x[i + 1] - step(i) : width - wide(list[i]) / 2);
            list.forEach(function (v, i) { mid[v] = x[i]; });
        }
        rows.forEach(function (list) { place(list, list.map(function () { return width / 2; })); });
        for (var turn = 0; turn < 12; turn++) {
            (turn % 2 ? rows : rows.slice().reverse()).forEach(function (list) {
                place(list, list.map(function (v) { return near[v] ? near[v].reduce(function (sum, u) { return sum + mid[u]; }, 0) / near[v].length : mid[v]; }));
            });
        }

        // down: the last row is the first to read
        var boxes = {}, top = [], bottom = [], y = PAD, from = width, to = 0;
        for (var r = rows.length - 1; r >= 0; r--) {
            var tall = 0;
            rows[r].forEach(function (v) {
                from = Math.min(from, mid[v] - wide(v) / 2);
                to = Math.max(to, mid[v] + wide(v) / 2);
                if (isLane(v)) return;
                var lines = wrap(titles[v], Math.floor((size - 10) / 6.6));
                boxes[v] = { x: mid[v] - size / 2, w: size, h: lines.length * LINE + 2 * PAD, lines: lines };
                tall = Math.max(tall, boxes[v].h);
            });
            rows[r].forEach(function (v) { if (!isLane(v)) boxes[v].y = y + (tall - boxes[v].h) / 2; });
            top[r] = y;
            bottom[r] = y + tall;
            y += tall + DROP;
        }
        var round = function (x) { return Math.round(x * 10) / 10; }, shift = PAD - from, arrows = [];
        members.forEach(function (s) {
            after[s].forEach(function (t) {
                var x = mid[s] + shift, d = 'M' + round(x) + ',' + round(boxes[s].y + boxes[s].h);
                for (var r = row[s]; r > row[t]; r--) {
                    var next = mid[r - 1 === row[t] ? t : lane(s, r - 1)] + shift, a = bottom[r], b = top[r - 1], h = (a + b) / 2;
                    d += ' L' + round(x) + ',' + round(a) + ' C' + [x, h, next, h, next, b].map(round).join(' ');
                    x = next;
                }
                arrows.push({ from: s, to: t, d: d + ' L' + round(x) + ',' + round(boxes[t].y - 4), x: round(x), y: round(boxes[t].y) });
            });
        });
        Object.keys(boxes).forEach(function (s) { boxes[s].x = round(boxes[s].x + shift); boxes[s].y = round(boxes[s].y); });
        return { width: Math.ceil(to - from + 2 * PAD), height: Math.ceil(y - DROP + PAD), boxes: boxes, arrows: arrows, crossings: Math.floor(best / 100) };
    }
    // END core

    if (typeof module !== 'undefined' && module.exports) { module.exports = { layout: layout }; return; }

    document.addEventListener('DOMContentLoaded', function () {
        var P = window.Progress, POSTS = window.POSTS, Names = window.Names, line = document.getElementById('my-map'), path = document.getElementById('path');
        if (!P || !POSTS || !Names || !line || !path) return;
        var el = P.el, SVG = 'http://www.w3.org/2000/svg', undo = null, used = {}, after = {}, needs = {}, current = null, drawn = 0;
        var fixed = [], moving = [];                 // what shows a post's mark: {slug, node, box}; moving: in the drawing of one path
        // used: how many posts build on each, directly or not; the most useful ones are named first
        POSTS.order.forEach(function (s) {
            P.ancestors(s, POSTS.before).forEach(function (f) { used[f] = (used[f] || 0) + 1; });
            (POSTS.before[s] || []).forEach(function (f) { (after[f] = after[f] || []).push(s); });
        });
        function byUse(a, b) { return (used[b] || 0) - (used[a] || 0) || POSTS.order.indexOf(a) - POSTS.order.indexOf(b); }
        function svg(tag, attrs, text) { var e = document.createElementNS(SVG, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); if (text) e.textContent = text; return e; }
        function here(s, text) { return P.link('#' + s, text || POSTS.titles[s]); }

        // ---- the marks
        function tick(node, slug, list) {            // a round box at the corner of a post in a drawing
            var r = node.querySelector('rect'), t = svg('g', { 'class': 'tick', role: 'checkbox', tabindex: 0, 'aria-label': 'I know ' + POSTS.titles[slug],
                transform: 'translate(' + (+r.getAttribute('x') + +r.getAttribute('width') - 3) + ',' + (+r.getAttribute('y') + 3) + ')' });
            t.appendChild(svg('circle', { r: 13, 'class': 'reach' }));        // a larger target for a finger
            t.appendChild(svg('circle', { r: 7 }));
            t.appendChild(svg('path', { d: 'M-3.5,0 L-1,3 L3.5,-3' }));
            t.appendChild(svg('title', {}, 'I know this'));
            t.addEventListener('click', function () { toggle(slug); });
            t.addEventListener('keydown', function (ev) { if (ev.key === ' ' || ev.key === 'Enter') { ev.preventDefault(); toggle(slug); } });
            node.closest('svg').appendChild(t);
            list.push({ slug: slug, node: node, box: t });
        }
        function checkbox(parent, before, slug, list) {
            var b = el('input');
            b.type = 'checkbox';
            b.setAttribute('aria-label', 'I know ' + POSTS.titles[slug]);
            b.addEventListener('change', function () { toggle(slug); });
            parent.insertBefore(b, before);
            list.push({ slug: slug, node: parent, box: b });
        }
        function toggle(slug) {
            var state = P.load(), before = JSON.stringify(state);
            if (P.has(state.known, slug)) { P.unmark(state, slug); undo = null; }
            else {
                var n = P.mark(state, slug, POSTS.before, P.today()).length;
                undo = n > 1 ? { text: 'Marked ' + POSTS.titles[slug] + ' and ' + (n === 2 ? 'the post' : 'the ' + (n - 1) + ' posts') + ' it builds on. ', state: before } : null;
            }
            P.save(state);
            show();
        }

        // hovering or focusing a post highlights everything to read before it: all its ancestors, with the arrows between them,
        // and the arrows out of it to what it leads to (dashed); the rest of that drawing fades
        function hover(drawing) {
            var links = Array.prototype.slice.call(drawing.querySelectorAll('.link')), into = {};
            function node(s) { return drawing.querySelector('.node[data-post="' + s + '"]'); }
            links.forEach(function (l) { (into[l.dataset.to] = into[l.dataset.to] || []).push(l); });
            function on(id) {
                drawing.classList.add('focus');
                node(id).classList.add('current');
                [id].concat(P.ancestors(id, POSTS.before)).forEach(function (s) {
                    if (s !== id) node(s).classList.add('near');
                    (into[s] || []).forEach(function (l) { l.classList.add('into'); });
                });
                links.forEach(function (l) { if (l.dataset.from === id) { l.classList.add('out'); node(l.dataset.to).classList.add('near'); } });
            }
            function off() {
                drawing.classList.remove('focus');
                links.forEach(function (l) { l.classList.remove('into', 'out'); });
                drawing.querySelectorAll('.near, .current').forEach(function (n) { n.classList.remove('near', 'current'); });
            }
            drawing.querySelectorAll('a').forEach(function (a) {
                var id = a.querySelector('.node').dataset.post;
                a.addEventListener('mouseenter', function () { on(id); });
                a.addEventListener('focus', function () { on(id); });
                a.addEventListener('mouseleave', off);
                a.addEventListener('blur', off);
            });
        }

        // ---- the whole map and the lists: their links lead to posts, for readers without JavaScript; here they choose one
        document.querySelectorAll('.whole-map svg').forEach(function (drawing) {
            hover(drawing);
            drawing.querySelectorAll('.node').forEach(function (n) { tick(n, n.dataset.post, fixed); n.closest('a').setAttribute('href', '#' + n.dataset.post); });
        });
        document.querySelectorAll('.whole-map .link').forEach(function (l) {      // the arrows' tooltips: "title needs reason"
            needs[l.dataset.to + ' ' + l.dataset.from] = l.querySelector('title').textContent;
        });
        document.querySelectorAll('.reading-list li').forEach(function (li) {
            var a = li.querySelector('a'), slug = a.getAttribute('href').split('/')[0];
            a.setAttribute('href', '#' + slug);
            checkbox(li, a, slug, fixed);
        });

        // ---- one post: the way to it, and where it leads
        path.textContent = '';
        var search = Names.box({ id: 'path-names', label: 'Choose a post', placeholder: 'Choose a post: type its name', choose: function (s) {
            var input = search.querySelector('input');
            input.value = '';
            input.dispatchEvent(new Event('input'));
            if (window.location.hash === '#' + s) choose(true); else window.location.hash = s;
        } });
        var one = el('div', 'one-path');
        path.appendChild(search);
        path.appendChild(one);

        function draw(s, members) {
            drawn = path.clientWidth;
            var plan = layout(s, members, POSTS.titles, POSTS.before, drawn - 2 * PAD), box = el('div', 'reading-map');
            var out = svg('svg', { viewBox: '0 0 ' + plan.width + ' ' + plan.height, width: plan.width, height: plan.height, role: 'group', 'aria-label': 'What to read before ' + POSTS.titles[s] + ', from top to bottom' });
            plan.arrows.forEach(function (a) {
                var g = svg('g', { 'class': 'link', 'data-from': a.from, 'data-to': a.to }), edge = svg('path', { 'class': 'edge', d: a.d });
                edge.appendChild(svg('title', {}, needs[a.to + ' ' + a.from]));
                g.appendChild(edge);
                g.appendChild(svg('path', { 'class': 'arrow', d: 'M' + (a.x - 4) + ',' + (a.y - 7) + ' L' + a.x + ',' + a.y + ' L' + (a.x + 4) + ',' + (a.y - 7) + ' z' }));
                out.appendChild(g);
            });
            box.appendChild(out);
            members.slice().reverse().forEach(function (m) {
                var b = plan.boxes[m], a = svg('a', { href: m === s ? s + '/index.html' : '#' + m }), g = svg('g', { 'class': 'node' + (m === s ? ' chosen' : ''), 'data-post': m }), text = svg('text', { 'text-anchor': 'middle' });
                g.appendChild(svg('rect', { x: b.x, y: b.y, width: b.w, height: b.h, rx: 6 }));
                b.lines.forEach(function (t, i) { text.appendChild(svg('tspan', { x: b.x + b.w / 2, y: b.y + PAD + LINE * (i + 0.76) }, t + (i < b.lines.length - 1 && t.slice(-1) !== '-' ? ' ' : ''))); });
                g.appendChild(text);
                a.appendChild(g);
                out.appendChild(a);
                tick(g, m, moving);
            });
            hover(out);
            return box;
        }

        // the post in the address, else today's suggestion of the index, else the example of the page
        function chosen() {
            var s = window.location.hash.slice(1), state = P.load(), begun = Object.keys(state.seen).length || Object.keys(state.known).length;
            return P.has(POSTS.titles, s) ? s : begun && P.suggest(state, POSTS.order, POSTS.before, P.today()) || path.dataset.example;
        }
        function choose(moved) {
            var s = current = chosen(), title = POSTS.titles[s], first = POSTS.before[s] || [], next = (after[s] || []).slice().sort(byUse);
            one.textContent = '';
            moving = [];
            var head = el('h3', null, title), row = el('p', 'choices'), go = P.link(s + '/index.html', 'Read this post →'), label = el('label', 'progress-line');
            head.tabIndex = -1;
            go.className = 'button';
            label.appendChild(document.createTextNode(' I know this'));
            checkbox(label, label.firstChild, s, moving);
            row.appendChild(go);
            row.appendChild(label);
            one.appendChild(head);
            one.appendChild(row);
            if (first.length) {
                one.appendChild(draw(s, [s].concat(P.ancestors(s, POSTS.before))));
                one.querySelectorAll('.node').forEach(function (n) {      // the lines are broken for usual letters; a wide font gets smaller ones
                    var text = n.querySelector('text'), room = +n.querySelector('rect').getAttribute('width') - 8, width = text.getBBox().width;
                    if (width > room) text.style.fontSize = Math.floor(120 * room / width) / 10 + 'px';
                });
                var why = el('p', 'path-why', 'Read first: ');
                first.forEach(function (f, i) {
                    if (i) why.appendChild(document.createTextNode('; '));
                    why.appendChild(here(f));
                    why.appendChild(document.createTextNode(', for ' + needs[s + ' ' + f].slice((title + ' needs ').length)));
                });
                why.appendChild(document.createTextNode('.'));
                one.appendChild(why);
            } else one.appendChild(el('p', 'path-why', 'It needs no other post.'));
            if (next.length) {
                var on = el('p', 'path-why', 'Leads to: ');
                next.forEach(function (n, i) { if (i) on.appendChild(document.createTextNode(', ')); on.appendChild(here(n)); });
                on.appendChild(document.createTextNode('.'));
                one.appendChild(on);
            }
            show();
            if (moved) {
                head.focus({ preventScroll: true });
                var top = path.getBoundingClientRect().top;
                if (top < 0 || top > window.innerHeight / 2) path.scrollIntoView({ block: 'start' });
            }
        }

        function names(list, limit) {
            var out = document.createDocumentFragment();
            list.slice(0, limit).forEach(function (s, i) {
                if (i) out.appendChild(document.createTextNode(i === Math.min(list.length, limit) - 1 && list.length <= limit ? ' and ' : ', '));
                out.appendChild(here(s));
            });
            if (list.length > limit) out.appendChild(document.createTextNode(' and ' + (list.length - limit) + ' more'));
            return out;
        }

        function show() {
            var state = P.load(), ready = P.ready(state, POSTS.order, POSTS.before);
            fixed.concat(moving).forEach(function (m) {
                var known = P.has(state.known, m.slug);
                m.node.classList.toggle('known', known);
                m.node.classList.toggle('ready', ready.indexOf(m.slug) !== -1);
                if (m.box.type === 'checkbox') m.box.checked = known;
                else { m.box.setAttribute('aria-checked', known); m.box.classList.toggle('on', known); }
            });
            document.querySelectorAll('.topic').forEach(function (t) {
                var n = t.querySelectorAll('li.known').length;
                t.querySelector('.topic-known').textContent = n ? ', you know ' + n : '';
            });
            var known = POSTS.order.filter(function (s) { return P.has(state.known, s); }).length;
            line.textContent = '';
            if (undo) {
                line.appendChild(document.createTextNode(undo.text));
                var u = el('button', null, 'Undo');
                u.type = 'button';
                u.addEventListener('click', function () { P.save(P.parse(undo.state)); undo = null; show(); });
                line.appendChild(u);
                line.appendChild(el('br'));
            }
            if (!known) {
                var first = POSTS.order.filter(function (s) { return used[s] && !POSTS.before[s]; }).sort(byUse);
                line.appendChild(document.createTextNode('Most paths begin with '));
                line.appendChild(names(first.slice(0, 5), 5));
                line.appendChild(document.createTextNode('.'));
                return;
            }
            line.appendChild(document.createTextNode('You know ' + known + ' of ' + POSTS.order.length + ' posts. '));
            if (ready.length) {
                line.appendChild(el('strong', null, 'Ready for you: '));
                line.appendChild(names(ready.sort(byUse), 6));
                line.appendChild(document.createTextNode('.'));
            }
        }
        choose();
        window.addEventListener('hashchange', function () { choose(true); });
        window.addEventListener('resize', function () { if (path.clientWidth !== drawn && one.querySelector('svg')) choose(); });
        window.addEventListener('pageshow', show);
        window.addEventListener('storage', show);
    });
})();
