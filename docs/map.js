// The personal side of reading-paths.html: a box at the corner of every post marks it as known, the posts that this makes
// ready to read stand out, and the line above the drawings names them. progress.js keeps the marks in this browser.
(function () {
    document.addEventListener('DOMContentLoaded', function () {
        var P = window.Progress, POSTS = window.POSTS, line = document.getElementById('my-map');
        if (!P || !POSTS || !line) return;
        var el = P.el, link = P.link, SVG = 'http://www.w3.org/2000/svg', undo = null, used = {};
        var nodes = {}, boxes = {};
        // used: how many posts build on each, directly or not; the most useful ones are named first
        POSTS.order.forEach(function (s) { P.ancestors(s, POSTS.before).forEach(function (f) { used[f] = (used[f] || 0) + 1; }); });
        function byUse(a, b) { return (used[b] || 0) - (used[a] || 0) || POSTS.order.indexOf(a) - POSTS.order.indexOf(b); }
        function svg(tag, attrs) { var e = document.createElementNS(SVG, tag); for (var k in attrs) e.setAttribute(k, attrs[k]); return e; }

        document.querySelectorAll('.reading-map .node').forEach(function (n) {
            var r = n.querySelector('rect'), slug = n.id;
            var t = svg('g', { 'class': 'tick', role: 'checkbox', tabindex: 0, 'aria-label': 'I know ' + POSTS.titles[slug],
                transform: 'translate(' + (+r.getAttribute('x') + +r.getAttribute('width') - 3) + ',' + (+r.getAttribute('y') + 3) + ')' });
            t.appendChild(svg('circle', { r: 13, 'class': 'reach' }));        // a larger target for a finger
            t.appendChild(svg('circle', { r: 7 }));
            t.appendChild(svg('path', { d: 'M-3.5,0 L-1,3 L3.5,-3' }));
            var title = svg('title', {});
            title.textContent = 'I know this';
            t.appendChild(title);
            t.addEventListener('click', function () { toggle(slug); });
            t.addEventListener('keydown', function (ev) { if (ev.key === ' ' || ev.key === 'Enter') { ev.preventDefault(); toggle(slug); } });
            n.closest('svg').appendChild(t);
            nodes[slug] = n;
            boxes[slug] = t;
        });
        document.querySelectorAll('.reading-alone li').forEach(function (li) {
            var a = li.querySelector('a'), slug = a.getAttribute('href').split('/')[0], b = el('input');
            b.type = 'checkbox';
            b.setAttribute('aria-label', 'I know ' + POSTS.titles[slug]);
            b.addEventListener('change', function () { toggle(slug); });
            li.insertBefore(b, a);
            nodes[slug] = li;
            boxes[slug] = b;
        });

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

        function names(list, limit) {
            var out = document.createDocumentFragment();
            list.slice(0, limit).forEach(function (s, i) {
                if (i) out.appendChild(document.createTextNode(i === Math.min(list.length, limit) - 1 && list.length <= limit ? ' and ' : ', '));
                out.appendChild(link(s + '/index.html', POSTS.titles[s]));
            });
            if (list.length > limit) out.appendChild(document.createTextNode(' and ' + (list.length - limit) + ' more'));
            return out;
        }

        function show() {
            var state = P.load(), ready = P.ready(state, POSTS.order, POSTS.before);
            Object.keys(nodes).forEach(function (s) {
                var known = P.has(state.known, s), b = boxes[s];
                nodes[s].classList.toggle('known', known);
                nodes[s].classList.toggle('ready', ready.indexOf(s) !== -1);
                if (b.type === 'checkbox') b.checked = known;
                else { b.setAttribute('aria-checked', known); b.classList.toggle('on', known); }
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
                line.appendChild(document.createTextNode('Tick the posts you know, and the map shows what you are ready for. Most paths begin with '));
                line.appendChild(names(first.slice(0, 5), 5));
                line.appendChild(document.createTextNode('.'));
                return;
            }
            line.appendChild(document.createTextNode('You know ' + known + ' of ' + POSTS.order.length + ' posts. '));
            if (ready.length) {
                line.appendChild(el('strong', null, 'Ready for you, outlined below: '));
                line.appendChild(names(ready.sort(byUse), 6));
                line.appendChild(document.createTextNode('.'));
            }
        }
        show();
        window.addEventListener('pageshow', show);
        window.addEventListener('storage', show);
    });
})();
