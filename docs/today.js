// Today's practice (today.html): ten questions from the daily review and the quiz together: what was missed first, then
// what else is due again, then new ones about what was read and about the weakest topics. One post to read comes at the
// end. The cards themselves come from review.js and quiz.js, and the answers count there too.
(function () {
    // BEGIN core
    function has(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }

    // the questions to ask now, as [{kind: 'recall' or 'quiz', key}]. data: {USES, TOPICS, questions}; random() is in [0, 1)
    function plan(state, data, day, limit, random) {
        var out = [], used = {}, topics = {}, due = [];
        var read = function (s) { return has(state.seen, s) || has(state.known, s); };
        var valid = function (key) { var k = key.split('/'); return has(data.USES, k[0]) && +k[1] < data.USES[k[0]].length; };
        Object.keys(state.quiz).filter(valid).forEach(function (key) {
            data.TOPICS[key.split('/')[0]].forEach(function (t) {
                var r = topics[t] = topics[t] || [0, 0];
                r[0] += state.quiz[key][0];
                r[1] += state.quiz[key][1];
            });
        });
        // how well the post's weakest topic went, from 0 to 1; a topic not asked about yet is in the middle
        var strength = function (s) { return Math.min.apply(null, data.TOPICS[s].map(function (t) { var r = topics[t] || [0, 0]; return (r[0] + 1) / (r[1] + 2); })); };
        var item = function (kind, key, when) { var s = key.split('/')[0]; return { kind: kind, key: key, post: s, when: when, strength: strength(s), mix: random() }; };
        var take = function (q) { used[q.post] = true; out.push(q); };

        // what was missed the last time (step 0) goes first, so that it does come back the next day
        var add = function (kind, key, step, when) { var q = item(kind, key, when); q.known = step ? 1 : 0; due.push(q); };
        Object.keys(state.cards).forEach(function (key) {
            var k = key.split('/');
            if (read(k[0]) && +k[1] < (data.questions[k[0]] || 0) && state.cards[key][1] <= day) add('recall', key, state.cards[key][0], state.cards[key][1]);
        });
        Object.keys(state.quiz).filter(valid).forEach(function (key) { if (state.quiz[key][3] <= day) add('quiz', key, state.quiz[key][2], state.quiz[key][3]); });
        due.sort(function (a, b) { return a.known - b.known || a.when - b.when || a.strength - b.strength || a.mix - b.mix; });
        due.slice(0, limit).forEach(take);

        // new ones, at most one about a post, from the review and the quiz in turn
        var recall = [], quiz = [];
        Object.keys(data.questions).filter(read).forEach(function (s) {
            for (var i = 0; i < data.questions[s]; i++) if (!has(state.cards, s + '/' + i)) { recall.push(item('recall', s + '/' + i, Math.max(state.seen[s] || 0, state.known[s] || 0))); break; }
        });
        recall.sort(function (a, b) { return b.when - a.when || a.mix - b.mix; });
        Object.keys(data.USES).forEach(function (s) {
            var open = data.USES[s].map(function (_, i) { return s + '/' + i; }).filter(function (key) { return !has(state.quiz, key); });
            if (open.length) quiz.push(item('quiz', open[Math.floor(random() * open.length)], read(s) ? 0 : 1));
        });
        quiz.sort(function (a, b) { return a.when - b.when || a.strength - b.strength || a.mix - b.mix; });
        var next = function (list) { while (list.length && has(used, list[0].post)) list.shift(); return list.shift(); };
        for (var turn = 0; out.length < limit; turn++) {
            var q = next(turn % 2 ? quiz : recall) || next(turn % 2 ? recall : quiz);
            if (!q) break;
            take(q);
        }

        // a review question names its post, so it must not come before a quiz question whose answer that post is
        out.forEach(function (q, i) {
            if (q.kind !== 'recall') return;
            for (var j = out.length - 1; j > i; j--) if (out[j].kind === 'quiz' && out[j].post === q.post) { out[i] = out[j]; out[j] = q; return; }
        });
        return out.map(function (q) { return { kind: q.kind, key: q.key }; });
    }
    // END core

    if (typeof module !== 'undefined' && module.exports) { module.exports = { plan: plan }; return; }

    document.addEventListener('DOMContentLoaded', function () {
        var P = window.Progress, POSTS = window.POSTS, Quiz = window.Quiz, Review = window.Review, box = document.getElementById('practice');
        if (!P || !POSTS || !Quiz || !Review || !box) return;
        var el = P.el, data = { USES: window.USES, TOPICS: window.TOPICS, questions: POSTS.questions };
        var list = [], total = 0, right = 0, news = '', kept = true;
        var card = el('div', 'card'), note = el('p', 'left');
        note.setAttribute('aria-live', 'polite');
        box.textContent = '';
        box.appendChild(card);
        box.appendChild(note);

        function done(state) { return state.today[0] === P.today() ? state.today : [P.today(), 0, 0]; }
        function start(count) {
            list = plan(P.load(), data, P.today(), count, Math.random);
            total = list.length;
            right = 0;
            show();
        }
        function count(state, knew) {
            var t = done(state);
            state.today = [t[0], t[1] + 1, t[2] + (knew ? 1 : 0)];
            kept = P.save(state);
            list.shift();
            if (knew) right++;
            note.textContent = kept ? '' : 'This browser doesn\'t let the page save anything, so your answers are lost when you leave.';
        }

        function show(moved) {
            if (!list.length) { end(moved); return; }
            var q = list[0], type = window.location.hash === '#type', place = (total - list.length + 1) + ' of ' + total;
            if (q.kind === 'recall') {
                Review.ask(card, q.key, { place: place, moved: moved, answered: function (knew) {
                    var state = P.load();
                    news = P.grade(state, q.key, knew, P.today(), POSTS.questions) ? 'You knew every question about ' + POSTS.titles[q.key.split('/')[0]] + ', so it is marked as known.' : '';
                    count(state, knew);
                    show(true);
                } });
            } else {
                var other = el('p', 'left'), a = P.link(type ? '#pick' : '#type', type ? 'Pick from four instead' : 'Harder: type the name instead');
                other.appendChild(a);
                Quiz.ask(card, q.key, { type: type, place: place, moved: moved, answered: function (knew) { other.remove(); count(P.load(), knew); }, next: function () { show(true); } });
                card.appendChild(other);
            }
            if (news) { card.insertBefore(el('p', 'news', news), card.firstChild); news = ''; }
        }

        function end(moved) {
            var state = P.load(), t = done(state), head = el('p', 'asked');
            card.textContent = '';
            if (news) { card.appendChild(el('p', 'news', news)); news = ''; }
            head.textContent = t[1] ? 'Done for today: ' + t[2] + ' of ' + t[1] + ' right.' : total ? 'Done: ' + right + ' of ' + total + ' right.' : 'Nothing to ask right now.';
            head.tabIndex = -1;
            card.appendChild(head);
            if (t[1] > t[2]) card.appendChild(el('p', null, 'What you missed comes back tomorrow, the rest after a few days.'));
            var tip = P.suggestion(state);
            if (tip) {
                var line = el('p');
                line.appendChild(el('strong', null, 'Now read: '));
                line.appendChild(tip);
                card.appendChild(line);
            }
            var row = el('p', 'choices');
            row.appendChild(Quiz.button('Ten more', function () { start(P.PRACTICE); }));
            card.appendChild(row);
            if (moved) head.focus({ preventScroll: true });
        }

        window.addEventListener('hashchange', function () { if (list.length && !card.querySelector('.verdict')) show(true); });
        start(Math.max(0, P.PRACTICE - done(P.load())[1]));
    });
})();
