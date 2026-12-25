// The quiz (quiz.html): names a problem and asks for the algorithm. #pick offers four answers, #type a box that finds posts
// by name as you type. The questions are the "Where to Use It" lists of the posts (uses-data.js, written by tools/quiz.py).
(function () {
    // BEGIN core
    // a question is 'post/number'; data: {USES, NEAR, TOPICS, NAMES, titles}; random() is in [0, 1)
    function has(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }
    function draw(list, random) { return list.splice(Math.floor(random() * list.length), 1)[0]; }
    function shuffle(list, random) { var rest = list.slice(), out = []; while (rest.length) out.push(draw(rest, random)); return out; }
    function use(data, key) { var k = key.split('/'); return data.USES[k[0]][+k[1]]; }

    // 'best' for the post the question was written for, 'also' for another one that solves it, else 'no'
    function judge(data, key, slug) {
        return slug === key.split('/')[0] ? 'best' : use(data, key)[2].indexOf(slug) !== -1 ? 'also' : 'no';
    }

    // the right post and three wrong ones: two that are close to it, then one of the same topic, then any
    function options(data, key, random) {
        var right = key.split('/')[0], out = [right], topics = data.TOPICS[right];
        var take = function (from, until) {
            var pool = from.filter(function (s) { return out.indexOf(s) === -1 && judge(data, key, s) === 'no'; });
            while (pool.length && out.length < until) out.push(draw(pool, random));
        };
        var all = Object.keys(data.USES);
        take(data.NEAR[right] || [], 3);
        take(all.filter(function (s) { return data.TOPICS[s].some(function (t) { return topics.indexOf(t) !== -1; }); }), 4);
        take(all, 4);
        return shuffle(out, random);
    }

    // all questions about these posts in random order, every post once before any comes twice
    function deck(data, slugs, random) {
        var out = [], round = shuffle(slugs, random), left = {};
        round.forEach(function (s) { left[s] = shuffle(data.USES[s].map(function (_, i) { return s + '/' + i; }), random); });
        while (round.length) {
            round = round.filter(function (s) { if (!left[s].length) return false; out.push(left[s].pop()); return true; });
        }
        return out;
    }

    function plain(text) { return text.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[\u2019']/g, '').replace(/[^a-z0-9]+/g, ' ').trim(); }

    // the posts whose names hold every typed word at the start of a word; those whose title begins with the text come first
    function find(data, text, limit) {
        var typed = plain(text);
        if (!typed) return [];
        var hits = Object.keys(data.titles).map(function (s) {
            var title = plain(data.titles[s]), all = ' ' + title + ' ' + plain(s) + ' ' + plain(data.NAMES[s] || '');
            var ok = typed.split(' ').every(function (w) { return all.indexOf(' ' + w) !== -1; });
            var inTitle = typed.split(' ').every(function (w) { return (' ' + title).indexOf(' ' + w) !== -1; });
            return { slug: s, title: data.titles[s], rank: !ok ? -1 : title.indexOf(typed) === 0 ? 0 : inTitle ? 1 : 2 };
        }).filter(function (h) { return h.rank >= 0; });
        hits.sort(function (a, b) { return a.rank - b.rank || (a.title < b.title ? -1 : 1); });
        return hits.slice(0, limit).map(function (h) { return h.slug; });
    }
    // END core

    if (typeof module !== 'undefined' && module.exports) { module.exports = { judge: judge, options: options, deck: deck, find: find, use: use }; return; }

    document.addEventListener('DOMContentLoaded', function () {
        var P = window.Progress, POSTS = window.POSTS, box = document.getElementById('quiz');
        if (!P || !POSTS || !window.USES || !box) return;
        var data = { USES: window.USES, NEAR: window.NEAR, TOPICS: window.TOPICS, NAMES: window.NAMES, titles: POSTS.titles };
        var el = P.el, AGAIN = 4;                    // a missed question comes back after this many others
        var from = 'all', cards = [], right = 0, asked = 0;

        function mode() { return window.location.hash === '#type' ? 'type' : 'pick'; }
        function button(text, fn) { var b = el('button', null, text); b.type = 'button'; b.addEventListener('click', fn); return b; }
        function link(slug, text) { var a = P.link(slug + '/index.html#where-to-use', text || POSTS.titles[slug]); return a; }
        function typeset() { if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise([card]).catch(function () { }); }

        // ---- above the questions: how to answer, and which posts to ask about
        var top = el('p', 'choices quiz-top'), modes = {};
        [['pick', 'Pick from 4'], ['type', 'Type the name']].forEach(function (m) {
            modes[m[0]] = button(m[1], function () { if (mode() !== m[0]) window.location.hash = m[0]; });
            top.appendChild(modes[m[0]]);
        });
        var label = el('label', null, 'Ask about '), select = el('select');
        function choice(value, text) { var o = el('option', null, text); o.value = value; select.appendChild(o); }
        function read() { var state = P.load(); return POSTS.order.filter(function (s) { return P.isRead(state, s); }); }
        choice('all', 'all posts');
        if (read().length) choice('read', 'posts I have read');
        var topics = {};
        POSTS.order.forEach(function (s) { data.TOPICS[s].forEach(function (t) { topics[t] = true; }); });
        Object.keys(topics).sort().forEach(function (t) { choice('#' + t, t); });
        label.appendChild(select);
        top.appendChild(label);
        select.addEventListener('change', function () { from = select.value; start(); });
        var card = el('div', 'card'), score = el('p', 'left');
        score.setAttribute('aria-live', 'polite');
        box.textContent = '';
        box.appendChild(top);
        box.appendChild(card);
        box.appendChild(score);

        function start() {
            var slugs = from === 'read' ? read() : POSTS.order.filter(function (s) { return from === 'all' || data.TOPICS[s].indexOf(from.slice(1)) !== -1; });
            cards = deck(data, slugs, Math.random);
            right = asked = 0;
            score.textContent = '';
            show();
        }

        function show(moved) {
            var key = cards[0];
            if (window.MathJax && MathJax.typesetClear) MathJax.typesetClear([card]);
            card.textContent = '';
            Object.keys(modes).forEach(function (m) { modes[m].setAttribute('aria-pressed', String(m === mode())); });
            if (!key) { card.appendChild(el('p', 'asked', 'That was the last question here.')); card.appendChild(button('Start again', start)); return; }
            var q = el('p', 'asked', 'How do you ' + use(data, key)[0] + '?');
            q.tabIndex = -1;
            card.appendChild(q);
            (mode() === 'type' ? typing : picking)(key);
            typeset();
            if (moved) (card.querySelector('input') || q).focus({ preventScroll: true });
        }

        // ---- four answers
        function picking(key) {
            var list = el('div', 'options');
            options(data, key, Math.random).forEach(function (s) {
                var b = button(POSTS.titles[s], function () { mark(list, s); answer(key, s); });
                b.dataset.post = s;
                list.appendChild(b);
            });
            card.appendChild(list);
        }
        function mark(list, chosen) {
            var key = cards[0];
            Array.prototype.forEach.call(list.children, function (b) {
                b.disabled = true;
                if (judge(data, key, b.dataset.post) !== 'no') { b.className = 'right'; b.textContent = '✓ ' + b.textContent; }
                else if (b.dataset.post === chosen) { b.className = 'wrong'; b.textContent = '✗ ' + b.textContent; }
            });
        }

        // ---- a name to type: the list opens with the first letter and holds only what fits
        function typing(key) {
            var wrap = el('div', 'finder-box'), input = el('input'), list = el('ul'), hits = [], at = -1;
            input.type = 'text';
            input.autocomplete = 'off';
            input.spellcheck = false;
            input.placeholder = 'Type its name';
            input.setAttribute('role', 'combobox');
            input.setAttribute('aria-label', 'The name of the algorithm');
            input.setAttribute('aria-autocomplete', 'list');
            input.setAttribute('aria-controls', 'quiz-names');
            list.id = 'quiz-names';
            list.setAttribute('role', 'listbox');
            list.setAttribute('aria-label', 'Matching posts');
            function open(yes) { list.hidden = !yes; input.setAttribute('aria-expanded', String(yes)); if (!yes) go(-1); }
            function go(i) {
                at = i;
                Array.prototype.forEach.call(list.children, function (li, k) { li.setAttribute('aria-selected', String(k === i)); });
                if (i >= 0) { input.setAttribute('aria-activedescendant', 'quiz-name-' + i); list.children[i].scrollIntoView({ block: 'nearest' }); }
                else input.removeAttribute('aria-activedescendant');
            }
            function choose(s) { wrap.remove(); row.remove(); answer(key, s); }
            input.addEventListener('input', function () {
                hits = find(data, input.value, 8);
                list.textContent = '';
                hits.forEach(function (s, i) {
                    var li = el('li', null, POSTS.titles[s]);
                    li.id = 'quiz-name-' + i;
                    li.setAttribute('role', 'option');
                    li.addEventListener('mousedown', function (ev) { ev.preventDefault(); });      // keep the focus in the box
                    li.addEventListener('click', function () { choose(s); });
                    list.appendChild(li);
                });
                if (!hits.length && input.value.trim()) { var none = el('li', 'none', 'No post has this name'); none.setAttribute('role', 'presentation'); list.appendChild(none); }
                open(!!list.firstChild);
                go(-1);
            });
            input.addEventListener('keydown', function (ev) {
                if (ev.isComposing) return;
                if ((ev.key === 'ArrowDown' || ev.key === 'ArrowUp') && hits.length) {
                    ev.preventDefault();
                    if (list.hidden) open(true);
                    go(ev.key === 'ArrowDown' ? (at + 1) % hits.length : (at <= 0 ? hits.length : at) - 1);
                } else if (ev.key === 'Enter' && !list.hidden && (at >= 0 || hits.length === 1)) {
                    ev.preventDefault();
                    choose(hits[Math.max(at, 0)]);
                } else if (ev.key === 'Escape') open(false);
            });
            input.addEventListener('blur', function () { open(false); });
            input.addEventListener('focus', function () { if (list.firstChild) open(true); });
            wrap.appendChild(input);
            wrap.appendChild(list);
            card.appendChild(wrap);
            open(false);
            var row = el('p', 'choices');
            row.appendChild(button('I don\'t know', function () { choose(null); }));
            card.appendChild(row);
        }

        // ---- the verdict; s is null for "I don't know"
        function answer(key, s) {
            var best = key.split('/')[0], how = s ? judge(data, key, s) : 'no', others = use(data, key)[2], out = el('div', 'verdict ' + (how === 'no' ? 'missed' : 'known'));
            cards.shift();
            asked++;
            if (how !== 'no') right++; else cards.splice(Math.min(AGAIN, cards.length), 0, key);
            var line = el('p');
            line.appendChild(el('strong', null, how === 'no' ? '✗ ' : '✓ '));
            if (how === 'also') { line.appendChild(link(s)); line.appendChild(document.createTextNode(' works too. This question was written for ')); }
            else line.appendChild(document.createTextNode(how === 'best' ? 'Yes, ' : s ? 'Not ' + POSTS.titles[s] + ' here, but ' : 'It is '));
            line.appendChild(link(best));
            line.appendChild(document.createTextNode('.'));
            out.appendChild(line);
            out.appendChild(el('p', 'answer', use(data, key)[1]));
            others = others.filter(function (o) { return o !== s; });
            if (others.length) {
                var more = el('p', 'left', 'Would work too: ');
                others.forEach(function (o, i) { if (i) more.appendChild(document.createTextNode(', ')); more.appendChild(link(o)); });
                out.appendChild(more);
            }
            card.appendChild(out);
            var row = el('p', 'choices'), next = button('Next', function () { show(true); });
            row.appendChild(next);
            card.appendChild(row);
            score.textContent = right + ' of ' + asked + ' right';
            typeset();
            next.focus({ preventScroll: true });
        }

        window.addEventListener('hashchange', function () { show(true); });
        start();
    });
})();
