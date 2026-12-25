// The daily review (review.html): asks the questions that progress.js picks, one at a time. The reader answers in their
// head, opens the answer and says whether they knew it.
(function () {
    var P = window.Progress, POSTS = window.POSTS, RECALL = window.RECALL;
    if (!P || !POSTS || !RECALL) return;
    var el = P.el, link = P.link;
    function button(text, fn) { var b = el('button', null, text); b.type = 'button'; b.addEventListener('click', fn); return b; }
    function typeset(e) {                            // MathJax may still be loading: it typesets the page itself when it is ready
        if (window.MathJax && MathJax.typesetPromise) MathJax.typesetPromise([e]).catch(function () { });
    }

    // fill a card with a question, for the review and for today's practice (today.js). opts: place ('1 of 5'), moved (take
    // the focus) and answered(knew)
    function ask(card, key, opts) {
        var slug = key.split('/')[0], qa = RECALL[slug][+key.split('/')[1]], top = el('p', 'left', opts.place + ' \u00b7 '), q = el('p', 'asked', qa[0]), row = el('p', 'choices');
        if (window.MathJax && MathJax.typesetClear) MathJax.typesetClear([card]);
        card.textContent = '';
        top.appendChild(link(slug + '/index.html', POSTS.titles[slug]));
        q.tabIndex = -1;
        row.appendChild(button('Show the answer', function () {
            card.insertBefore(el('p', 'answer', qa[1]), row);
            row.textContent = '';
            var knew = button('I knew it', function () { opts.answered(true); });
            row.appendChild(knew);
            row.appendChild(document.createTextNode(' '));
            row.appendChild(button('Not quite', function () { opts.answered(false); }));
            knew.focus({ preventScroll: true });
            typeset(card);
        }));
        [top, q, row].forEach(function (e) { card.appendChild(e); });
        typeset(card);
        if (opts.moved) q.focus({ preventScroll: true });
    }
    window.Review = { ask: ask };

    document.addEventListener('DOMContentLoaded', function () {
        var box = document.getElementById('review');
        if (!box) return;
        var message = document.getElementById('review-message');
        var session = [], total = 0, practice = false, news = '';        // keys left to ask, how many there were, what was just learnt

        function clear() {
            if (window.MathJax && MathJax.typesetClear) MathJax.typesetClear([box]);
            box.textContent = '';
        }
        function plural(n, one, many) { return n + ' ' + (n === 1 ? one : many); }

        function start(limit) {
            practice = false;
            session = P.queue(P.load(), POSTS.questions, P.today(), limit);
            total = session.length;
            next();
        }
        // five random questions from any post, for a reader who has read none yet; nothing is saved
        function tryOut() {
            practice = true;
            session = [];
            while (session.length < P.DAILY) {
                var s = POSTS.order[Math.floor(Math.random() * POSTS.order.length)], k = s + '/' + Math.floor(Math.random() * POSTS.questions[s]);
                if (session.indexOf(k) === -1) session.push(k);
            }
            total = session.length;
            next();
        }

        function next(moved) {
            clear();
            if (news) { box.appendChild(el('p', 'news', news)); news = ''; }
            if (session.length) card(session[0], moved); else end(moved);
            typeset(box);
            status();
        }

        function card(key, moved) {
            var c = el('div', 'card');
            box.appendChild(c);
            ask(c, key, { place: (total - session.length + 1) + ' of ' + total, moved: moved, answered: function (knew) { answer(key, knew); } });
        }

        function answer(key, knew) {
            session.shift();
            if (!practice) {
                var state = P.load();
                if (P.grade(state, key, knew, P.today(), POSTS.questions)) news = 'You knew every question about ' + POSTS.titles[key.split('/')[0]] + ', so it is marked as known.';
                if (!P.save(state)) message.textContent = 'This browser doesn\'t let the page save anything, so your answers are lost when you leave.';
            }
            next(true);
        }

        // nothing left to ask: say why, and what to do next
        function end(moved) {
            var state = P.load(), day = P.today(), read = POSTS.order.filter(function (s) { return P.isRead(state, s); }).length;
            var more = P.queue(state, POSTS.questions, day, P.DAILY).length, text;
            if (practice) text = 'That was a taste. The review asks about posts you have read, so read one first.';
            else if (!read) text = 'You haven\'t read a post yet. One counts as read when you reach its questions at the end.';
            else if (total || P.left(state, day) < P.DAILY) text = 'Done for today.';
            else text = 'Nothing is due today.';
            if (!practice && read && !more) {
                var days = Object.keys(state.cards).map(function (k) { return state.cards[k][1]; }).filter(function (d) { return d > day; });
                if (days.length) {
                    var soon = Math.min.apply(null, days);
                    text += ' The next question comes back ' + (soon === day + 1 ? 'tomorrow' : 'in ' + plural(soon - day, 'day', 'days')) + '.';
                }
            }
            var p = el('p', 'asked', text);
            p.tabIndex = -1;
            box.appendChild(p);
            var tip = P.suggestion(state);
            if (tip) {
                var line = el('p');
                line.appendChild(el('strong', null, 'Read next: '));
                line.appendChild(tip);
                box.appendChild(line);
            }
            var row = el('p', 'choices');
            if (!practice && more) row.appendChild(button(plural(more, 'more question', 'more questions'), function () { start(P.DAILY); }));
            if (!read) row.appendChild(button(practice ? 'Five others' : 'Try five questions from any post', tryOut));
            if (row.firstChild) box.appendChild(row);
            if (moved) p.focus({ preventScroll: true });
        }

        // ---- the reader's own data
        function status() {
            var state = P.load(), known = Object.keys(state.known).filter(function (s) { return POSTS.titles[s]; }).length;
            var read = POSTS.order.filter(function (s) { return P.isRead(state, s); }).length, line = document.getElementById('review-known');
            var quiz = Object.keys(state.quiz);
            document.getElementById('review-data').hidden = !read && !quiz.length;
            line.textContent = 'Posts read: ' + read + '. Known: ' + known + '. ';
            if (quiz.length) line.appendChild(document.createTextNode('Quiz questions known: ' + quiz.filter(function (k) { return state.quiz[k][2]; }).length + ' of ' + quiz.length + ' asked. '));
            line.appendChild(link('reading-paths.html', 'Your reading map →'));
        }
        document.getElementById('save-progress').addEventListener('click', function () {
            var a = el('a');
            a.href = URL.createObjectURL(new Blob([JSON.stringify(P.load())], { type: 'application/json' }));
            a.download = 'fantastic-algorithms-progress.json';
            document.body.appendChild(a);
            a.click();
            a.remove();
            setTimeout(function () { URL.revokeObjectURL(a.href); }, 1000);
        });
        document.getElementById('load-progress').addEventListener('change', function (ev) {
            var input = ev.target, file = input.files[0];
            if (!file) return;
            file.text().then(function (text) {
                var state = P.parse(text), n = POSTS.order.filter(function (s) { return P.isRead(state, s); }).length;
                input.value = '';
                var answered = function (st) { return Object.keys(st.quiz).length; };
                if (!n && !answered(state)) { message.textContent = 'There is no progress in this file.'; return; }
                var mine = POSTS.order.filter(function (s) { return P.isRead(P.load(), s); }).length;
                var sum = function (posts, st) { return '(' + plural(posts, 'post', 'posts') + ' read, ' + plural(answered(st), 'quiz question', 'quiz questions') + ' answered)'; };
                if ((mine || answered(P.load())) && !window.confirm('Replace your progress here ' + sum(mine, P.load()) + ' with the copy ' + sum(n, state) + '?')) return;
                P.save(state);
                start(P.left(state, P.today()));
                message.textContent = 'The copy is loaded.';
            });
        });
        document.getElementById('forget-progress').addEventListener('click', function () {
            if (!window.confirm('Forget everything you have read and answered? This can\'t be undone.')) return;
            P.forget();
            message.textContent = '';
            start(P.DAILY);
        });

        start(P.left(P.load(), P.today()));
    });
})();
