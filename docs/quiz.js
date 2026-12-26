// The quiz (quiz.html): names a problem and asks for the algorithm. #pick offers four answers, #type a box that finds posts
// by name as you type. The questions are the "Where to Use It" lists of the posts (uses-data.js, written by tools/quiz.py).
// Scores are kept with the reading progress in this browser (progress.js: quiz and days).
(function () {
    // BEGIN core
    // a question is 'post/number'; data: {USES, NEAR, TOPICS}; random() is in [0, 1)
    function has(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }
    function draw(list, random) { return list.splice(Math.floor(random() * list.length), 1)[0]; }
    function shuffle(list, random) { var rest = list.slice(), out = []; while (rest.length) out.push(draw(rest, random)); return out; }
    function use(data, key) { var k = key.split('/'); return data.USES[k[0]][+k[1]]; }

    // 'best' for the post the question was written for, 'also' for another one that solves it, else 'no'
    function judge(data, key, slug) {
        return slug === key.split('/')[0] ? 'best' : use(data, key)[2].indexOf(slug) !== -1 ? 'also' : 'no';
    }

    // the right post and three wrong ones: a twin for each word of the right title that the question hints at (quiz.py), then
    // posts that are close to it, up to two wrong ones in all, then one of the same topic, then any
    function options(data, key, random) {
        var right = key.split('/')[0], out = [right], topics = data.TOPICS[right];
        var take = function (from, until) {
            var pool = from.filter(function (s) { return out.indexOf(s) === -1 && judge(data, key, s) === 'no'; });
            while (pool.length && out.length < until) out.push(draw(pool, random));
        };
        var all = Object.keys(data.USES);
        (use(data, key)[3] || []).forEach(function (twins) {
            if (!twins.some(function (s) { return out.indexOf(s) !== -1; })) take(twins, Math.min(out.length + 1, 4));
        });
        take(data.NEAR[right] || [], 3);
        take(all.filter(function (s) { return data.TOPICS[s].some(function (t) { return topics.indexOf(t) !== -1; }); }), 4);
        take(all, 4);
        return shuffle(out, random);
    }

    // all questions about these posts: first those that are due again, the longest overdue first, then the new ones, then
    // those that have time. quiz: the saved answers
    function deck(data, slugs, random, quiz, day) {
        var all = fresh(data, slugs, random);
        if (!quiz) return all;
        var asked = all.filter(function (k) { return has(quiz, k); });
        asked.sort(function (a, b) { return quiz[a][3] - quiz[b][3]; });
        return asked.filter(function (k) { return quiz[k][3] <= day; }).concat(all.filter(function (k) { return !has(quiz, k); }),
            asked.filter(function (k) { return quiz[k][3] > day; }));
    }
    // in random order, every post once before any comes twice
    function fresh(data, slugs, random) {
        var out = [], round = shuffle(slugs, random), left = {};
        round.forEach(function (s) { left[s] = shuffle(data.USES[s].map(function (_, i) { return s + '/' + i; }), random); });
        while (round.length) {
            round = round.filter(function (s) { if (!left[s].length) return false; out.push(left[s].pop()); return true; });
        }
        return out;
    }

    // save an answer: known questions come back after steps[1], steps[2], ... days, missed ones after steps[0]. Only the
    // first answer of a day counts, since a question missed a minute ago is no test; returns whether it counted
    function grade(state, key, knew, day, steps) {
        var q = has(state.quiz, key) ? state.quiz[key] : null;
        if (q && q[3] - steps[q[2]] >= day) return false;
        var step = knew ? Math.min((q ? q[2] : 0) + 1, steps.length - 1) : 0, today = state.days[day] || [0, 0];
        state.quiz[key] = [(q ? q[0] : 0) + (knew ? 1 : 0), (q ? q[1] : 0) + 1, step, day + steps[step]];
        state.days[day] = [today[0] + (knew ? 1 : 0), today[1] + 1];
        Object.keys(state.days).forEach(function (d) { if (+d <= day - KEEP) delete state.days[d]; });
        return true;
    }
    var KEEP = 30;                                   // days that are remembered one by one

    // per topic that was asked about: answers right and asked, questions known now, and how many there are; weakest first
    function scores(data, quiz) {
        var by = {};
        Object.keys(data.USES).forEach(function (s) {
            data.USES[s].forEach(function (_, i) {
                var q = has(quiz, s + '/' + i) ? quiz[s + '/' + i] : null;
                data.TOPICS[s].forEach(function (t) {
                    var r = by[t] = by[t] || { topic: t, right: 0, asked: 0, known: 0, total: 0 };
                    r.total++;
                    if (q) { r.right += q[0]; r.asked += q[1]; if (q[2]) r.known++; }
                });
            });
        });
        return Object.keys(by).map(function (t) { return by[t]; }).filter(function (r) { return r.asked; })
            .sort(function (a, b) { return a.right / a.asked - b.right / b.asked || b.asked - a.asked || (a.topic < b.topic ? -1 : 1); });
    }
    // right and asked over the last n days, today included
    function lately(days, day, n) {
        return Object.keys(days).reduce(function (sum, d) { return +d > day - n && +d <= day ? [sum[0] + days[d][0], sum[1] + days[d][1]] : sum; }, [0, 0]);
    }

    // END core

    if (typeof module !== 'undefined' && module.exports) { module.exports = { judge: judge, options: options, deck: deck, use: use, grade: grade, scores: scores, lately: lately }; return; }

    var P = window.Progress, POSTS = window.POSTS;
    if (!P || !POSTS || !window.USES) return;
    var data = { USES: window.USES, NEAR: window.NEAR, TOPICS: window.TOPICS }, el = P.el;
    function button(text, fn) { var b = el('button', null, text); b.type = 'button'; b.addEventListener('click', fn); return b; }
    function link(slug, text) { return P.link(slug + '/index.html#where-to-use', text || POSTS.titles[slug]); }
    function typeset(card) { if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise([card]).catch(function () { }); }

    // fill a card with a question, and save its answer. opts: type (a name to type, not four answers), place ('3 of 10', to be
    // shown above it), moved (take the focus), answered(right, saved) and next(), called on an answer and on Next
    function ask(card, key, opts) {
        if (window.MathJax && MathJax.typesetClear) MathJax.typesetClear([card]);
        card.textContent = '';
        if (opts.place) card.appendChild(el('p', 'left', opts.place + ' \u00b7 Which algorithm?'));
        var q = el('p', 'asked', 'How do you ' + use(data, key)[0] + '?');
        q.tabIndex = -1;
        card.appendChild(q);
        if (opts.type) typing(); else picking();
        typeset(card);
        if (opts.moved) (card.querySelector('input') || q).focus({ preventScroll: true });

        // ---- four answers
        function picking() {
            var list = el('div', 'options');
            options(data, key, Math.random).forEach(function (s) {
                var b = button(POSTS.titles[s], function () { mark(list, s); answer(s); });
                b.dataset.post = s;
                list.appendChild(b);
            });
            card.appendChild(list);
        }
        function mark(list, chosen) {
            Array.prototype.forEach.call(list.children, function (b) {
                b.disabled = true;
                if (judge(data, key, b.dataset.post) !== 'no') { b.className = 'right'; b.textContent = '✓ ' + b.textContent; }
                else if (b.dataset.post === chosen) { b.className = 'wrong'; b.textContent = '✗ ' + b.textContent; }
            });
        }

        // ---- a name to type, in the box of names.js
        function typing() {
            function choose(s) { wrap.remove(); row.remove(); answer(s); }
            var wrap = window.Names.box({ id: 'quiz-names', label: 'The name of the algorithm', placeholder: 'Type its name', choose: choose });
            card.appendChild(wrap);
            var row = el('p', 'choices');
            row.appendChild(button('I don\'t know', function () { choose(null); }));
            card.appendChild(row);
        }

        // ---- the verdict; s is null for "I don't know"
        function answer(s) {
            var best = key.split('/')[0], how = s ? judge(data, key, s) : 'no', others = use(data, key)[2], out = el('div', 'verdict ' + (how === 'no' ? 'missed' : 'known'));
            var state = P.load();
            grade(state, key, how !== 'no', P.today(), P.STEPS);
            var kept = P.save(state);
            opts.answered(how !== 'no', kept);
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
            var row = el('p', 'choices'), next = button('Next', opts.next);
            row.appendChild(next);
            card.appendChild(row);
            typeset(card);
            next.focus({ preventScroll: true });
        }
    }
    window.Quiz = { ask: ask, button: button };

    document.addEventListener('DOMContentLoaded', function () {
        var box = document.getElementById('quiz');
        if (!box) return;
        var AGAIN = 4;                    // a missed question comes back after this many others
        var from = 'all', cards = [], right = 0, asked = 0;

        function mode() { return window.location.hash === '#type' ? 'type' : 'pick'; }

        // ---- above the questions: how to answer, and which posts to ask about
        var top = el('p', 'choices quiz-top'), modes = {};
        [['pick', 'Pick from 4'], ['type', 'Type the name']].forEach(function (m) {
            modes[m[0]] = button(m[1], function () { if (mode() !== m[0]) window.location.hash = m[0]; });
            top.appendChild(modes[m[0]]);
        });
        var label = el('label', null, 'Ask about '), select = el('select');
        function choice(value, text) { var o = el('option', null, text); o.value = value; select.appendChild(o); }
        function read() { var state = P.load(); return POSTS.order.filter(function (s) { return P.isRead(state, s); }); }
        function missed(quiz) { return Object.keys(quiz).filter(function (k) { return !quiz[k][2] && window.USES[k.split('/')[0]] && use(data, k); }); }
        choice('all', 'all posts');
        choice('read', 'posts I have read');
        choice('missed', 'what I missed');
        function offer() {                           // the reader's own choices, once there is something in them
            select.children[1].hidden = select.children[1].disabled = !read().length;
            select.children[2].hidden = select.children[2].disabled = !missed(P.load().quiz).length && from !== 'missed';
        }
        var topics = {};
        POSTS.order.forEach(function (s) { data.TOPICS[s].forEach(function (t) { topics[t] = true; }); });
        Object.keys(topics).sort().forEach(function (t) { choice('#' + t, t); });
        label.appendChild(select);
        top.appendChild(label);
        select.addEventListener('change', function () { from = select.value; start(); });
        var card = el('div', 'card'), score = el('p', 'left'), board = el('div', 'board');
        score.setAttribute('aria-live', 'polite');
        box.textContent = '';
        box.appendChild(top);
        box.appendChild(card);
        box.appendChild(score);
        box.appendChild(board);

        function start() {
            var state = P.load();
            var slugs = from === 'read' ? read() : POSTS.order.filter(function (s) { return from[0] !== '#' || data.TOPICS[s].indexOf(from.slice(1)) !== -1; });
            cards = deck(data, slugs, Math.random, state.quiz, P.today());
            if (from === 'missed') { var again = missed(state.quiz); cards = cards.filter(function (k) { return again.indexOf(k) !== -1; }); }
            right = asked = 0;
            score.textContent = '';
            show();
            scoreboard();
        }

        // ---- below the questions: what is known, by day and by topic
        function scoreboard() {
            var state = P.load(), day = P.today(), rows = scores(data, state.quiz), now = lately(state.days, day, 1), week = lately(state.days, day, 7), month = lately(state.days, day, KEEP);
            offer();
            board.textContent = '';
            if (!rows.length) return;
            var of = function (n) { return n[0] + ' of ' + n[1]; };
            board.appendChild(el('h3', null, 'Your Scores'));
            board.appendChild(el('p', null, 'Right today: ' + of(now) + '. In 7 days: ' + of(week) + '. In ' + KEEP + ' days: ' + of(month) + '.'));
            var table = el('table'), head = el('tr');
            ['Topic', 'Right', '', 'Known now'].forEach(function (t) { head.appendChild(el('th', null, t)); });
            table.appendChild(head);
            rows.forEach(function (r) {
                var tr = el('tr'), name = el('td'), percent = Math.round(100 * r.right / r.asked), bar = el('td'), meter = el('meter');
                name.appendChild(button(r.topic, function () { select.value = from = '#' + r.topic; start(); box.scrollIntoView({ block: 'start' }); }));
                name.firstChild.title = 'Ask about ' + r.topic;
                meter.max = 100;
                meter.value = percent;
                meter.setAttribute('aria-label', percent + '% right');
                bar.appendChild(meter);
                [name, el('td', null, r.right + ' of ' + r.asked), bar, el('td', null, r.known + ' of ' + r.total)].forEach(function (td) { tr.appendChild(td); });
                table.appendChild(tr);
            });
            board.appendChild(table);
            var note = el('p', 'left', 'The weakest topic comes first; click one to practise it. A question counts once a day. The scores are kept in this browser only, and sent nowhere. ');
            note.appendChild(P.link('review.html#review-data', 'Save or load a copy →'));
            board.appendChild(note);
            var row = el('p', 'choices');
            row.appendChild(button('Forget my scores', function () {
                if (!window.confirm('Forget all your answers in the quiz? What you have read stays. This can\'t be undone.')) return;
                var state = P.load();
                state.quiz = {};
                state.days = {};
                P.save(state);
                if (from === 'missed') select.value = from = 'all';
                start();
            }));
            board.appendChild(row);
        }

        function show(moved) {
            var key = cards[0];
            Object.keys(modes).forEach(function (m) { modes[m].setAttribute('aria-pressed', String(m === mode())); });
            if (!key) { card.textContent = ''; card.appendChild(el('p', 'asked', 'That was the last question here.')); card.appendChild(button('Start again', start)); return; }
            ask(card, key, { type: mode() === 'type', moved: moved, next: function () { show(true); }, answered: function (knew, kept) {
                cards.shift();
                asked++;
                if (knew) right++; else cards.splice(Math.min(AGAIN, cards.length), 0, key);
                score.textContent = right + ' of ' + asked + ' right in this round' + (kept ? '' : '. This browser doesn\'t let the page save anything, so your scores are lost when you leave');
                if (kept) scoreboard();
            } });
        }

        window.addEventListener('hashchange', function () { show(true); });
        window.addEventListener('storage', scoreboard);      // answered in another tab
        start();
    });
})();
