// What a reader has read and remembers, kept in this browser only (localStorage 'progress'). Every post loads this file:
// a post counts as read once its Check Yourself section has been on the screen, and a box there marks it as known.
// review.js asks the questions, map.js marks the reading paths, and the index shows the suggestion of the day.
//   seen:  {post: day it was last read}      known: {post: day it was marked}
//   cards: {'post/question number': [step, day it is due]}      done: [day, questions answered on it]
//   quiz:  {'post/use number': [times right, times asked, step, day it is due]}      days: {day: [right, asked] in the quiz}
//   today: [day, questions asked in its practice, how many were right]
(function () {
    // BEGIN core
    var DAILY = 5;                                   // questions a day in the review
    var PRACTICE = 10;                               // and in today's practice, which asks from the review and the quiz
    var STEPS = [1, 3, 7, 16, 35, 80];               // days until a question comes back: missed 1, then known once, twice, ...

    // days are whole numbers and change at the reader's own midnight
    function today(now) {
        var d = now || new Date();
        return Math.floor((d.getTime() - d.getTimezoneOffset() * 60000) / 86400000);
    }

    // saved text back into a state; anything damaged or of another shape is dropped
    function parse(text) {
        var raw, out = { seen: {}, known: {}, cards: {}, done: [0, 0], quiz: {}, days: {}, today: [0, 0, 0] };
        try { raw = JSON.parse(text); } catch (e) { return out; }
        if (!raw || typeof raw !== 'object') return out;
        var int = function (x) { return typeof x === 'number' && isFinite(x) && Math.floor(x) === x && x >= 0; };
        ['seen', 'known'].forEach(function (k) {
            Object.keys(raw[k] || {}).forEach(function (s) { if (/^[a-z0-9-]+$/.test(s) && int(raw[k][s])) out[k][s] = raw[k][s]; });
        });
        Object.keys(raw.cards || {}).forEach(function (c) {
            var v = raw.cards[c];
            if (/^[a-z0-9-]+\/\d+$/.test(c) && Array.isArray(v) && int(v[0]) && v[0] < STEPS.length && int(v[1])) out.cards[c] = [v[0], v[1]];
        });
        if (Array.isArray(raw.done) && int(raw.done[0]) && int(raw.done[1])) out.done = [raw.done[0], raw.done[1]];
        if (Array.isArray(raw.today) && raw.today.length === 3 && raw.today.every(int) && raw.today[2] <= raw.today[1]) out.today = raw.today;
        Object.keys(raw.quiz || {}).forEach(function (c) {
            var v = raw.quiz[c];
            if (/^[a-z0-9-]+\/\d+$/.test(c) && Array.isArray(v) && v.length === 4 && v.every(int) && v[0] <= v[1] && v[1] && v[2] < STEPS.length) out.quiz[c] = v;
        });
        Object.keys(raw.days || {}).forEach(function (d) {
            var v = raw.days[d];
            if (/^\d+$/.test(d) && Array.isArray(v) && v.length === 2 && v.every(int) && v[0] <= v[1]) out.days[d] = v;
        });
        return out;
    }

    function hash(text) {                            // FNV-1a, then mixed: a fixed random-looking number per text
        var h = 2166136261;
        for (var i = 0; i < text.length; i++) h = Math.imul(h ^ text.charCodeAt(i), 16777619);
        h = Math.imul(h ^ (h >>> 16), 2246822507);
        h = Math.imul(h ^ (h >>> 13), 3266489909);
        return (h ^ (h >>> 16)) >>> 0;
    }

    function has(o, k) { return Object.prototype.hasOwnProperty.call(o, k); }
    function isRead(state, s) { return has(state.seen, s) || has(state.known, s); }

    // the questions to ask now: those due, the longest overdue first and mixed within a day, then new ones, the first
    // question of each post before any second one, the latest read post first. counts: {post: number of questions}
    function queue(state, counts, day, limit) {
        var due = [], fresh = [];
        Object.keys(counts).forEach(function (s) {
            if (!isRead(state, s)) return;
            for (var i = 0; i < counts[s]; i++) {
                var key = s + '/' + i, c = has(state.cards, key) ? state.cards[key] : null;
                if (!c) fresh.push({ key: key, i: i, day: Math.max(state.seen[s] || 0, state.known[s] || 0) });
                else if (c[1] <= day) due.push({ key: key, day: c[1] });
            }
        });
        var mix = function (a, b) { return hash(day + a.key) - hash(day + b.key); };
        due.sort(function (a, b) { return a.day - b.day || mix(a, b); });
        fresh.sort(function (a, b) { return a.i - b.i || b.day - a.day || mix(a, b); });
        return due.concat(fresh).slice(0, limit).map(function (c) { return c.key; });
    }

    function left(state, day) { return state.done[0] === day ? Math.max(0, DAILY - state.done[1]) : DAILY; }

    // an answer moves the question one step up, or back to the start; returns true when it was the last of the post's
    // questions to be known, which marks the post as known
    function grade(state, key, knew, day, counts) {
        var s = key.split('/')[0], step = has(state.cards, key) ? state.cards[key][0] : 0;
        step = knew ? Math.min(step + 1, STEPS.length - 1) : 0;
        state.cards[key] = [step, day + STEPS[step]];
        state.done = [day, (state.done[0] === day ? state.done[1] : 0) + 1];
        if (!knew || has(state.known, s)) return false;
        for (var i = 0; i < counts[s]; i++) if (!has(state.cards, s + '/' + i) || state.cards[s + '/' + i][0] === 0) return false;
        state.known[s] = day;
        return true;
    }

    // before: {post: [posts to read first]}
    function ancestors(s, before) {
        var out = [], stack = [s], met = {};
        while (stack.length) {
            (before[stack.pop()] || []).forEach(function (f) { if (!has(met, f)) { met[f] = true; out.push(f); stack.push(f); } });
        }
        return out;
    }
    function descendants(s, before) {
        return Object.keys(before).filter(function (p) { return ancestors(p, before).indexOf(s) !== -1; });
    }

    // knowing a post means knowing what it builds on; returns the posts that were not marked before
    function mark(state, s, before, day) {
        return [s].concat(ancestors(s, before)).filter(function (p) {
            if (has(state.known, p)) return false;
            state.known[p] = day;
            return true;
        });
    }
    function unmark(state, s) { delete state.known[s]; }

    // the posts that build on something and whose posts to read first are all known
    function ready(state, order, before) {
        return order.filter(function (s) {
            return !has(state.known, s) && (before[s] || []).length && before[s].every(function (f) { return has(state.known, f); });
        });
    }

    // one unread post a day: one that builds on what was read, else one that others build on, else any. The post with the
    // highest hash of day and name wins (rendezvous hashing), so the choice stays put when other posts are read
    function suggest(state, order, before, day) {
        var open = order.filter(function (s) { return !isRead(state, s) && (before[s] || []).every(function (f) { return isRead(state, f); }); });
        var next = open.filter(function (s) { return (before[s] || []).length; }), used = {};
        Object.keys(before).forEach(function (p) { before[p].forEach(function (f) { used[f] = true; }); });
        var start = open.filter(function (s) { return has(used, s); });
        var from = next.length ? next : start.length ? start : open;
        return from.reduce(function (best, s) { return best === null || hash(day + s) > hash(day + best) ? s : best; }, null);
    }
    // END core

    var KEY = 'progress';
    function load() {
        var text = null;
        try { text = localStorage.getItem(KEY); } catch (e) { }
        return parse(text);
    }
    function save(state) {                           // false when the browser refuses, e.g. with storage switched off
        try { localStorage.setItem(KEY, JSON.stringify(state)); return true; } catch (e) { return false; }
    }
    function forget() { try { localStorage.removeItem(KEY); } catch (e) { } }

    var api = { DAILY: DAILY, PRACTICE: PRACTICE, STEPS: STEPS, today: today, parse: parse, queue: queue, left: left, grade: grade, isRead: isRead, has: has,
        ancestors: ancestors, descendants: descendants, mark: mark, unmark: unmark, ready: ready, suggest: suggest, load: load, save: save, forget: forget };
    if (typeof module !== 'undefined' && module.exports) { module.exports = api; return; }
    window.Progress = api;

    function el(tag, cls, text) { var e = document.createElement(tag); if (cls) e.className = cls; if (text !== undefined) e.textContent = text; return e; }
    function link(href, text) { var a = el('a', null, text); a.href = href; return a; }
    api.el = el;
    api.link = link;

    // a sentence that suggests today's post, with its link; posts-data.js brings window.POSTS
    api.suggestion = function (state) {
        var P = window.POSTS, s = suggest(state, P.order, P.before, today()), out = el('span');
        if (!s) return null;
        out.appendChild(link(s + '/index.html', P.titles[s]));
        var first = P.before[s] || [], n = first.length ? 0 : descendants(s, P.before).length;
        out.appendChild(document.createTextNode(first.length ? '. It builds on ' + first.map(function (f) { return P.titles[f]; }).join(' and ') + ', which you have read.'
            : n ? '. It needs nothing else, and ' + n + (n === 1 ? ' post builds' : ' posts build') + ' on it.' : '. It needs nothing else.'));
        return out;
    };

    // ---- a post: note that it was read, and offer to mark it as known
    function post() {
        var head = document.getElementById('recall'), m = /([a-z0-9-]+)\/[^\/]*$/.exec(window.location.pathname);
        if (!head || !m) return;
        var slug = m[1], questions = document.querySelectorAll('details.recall'), last = questions[questions.length - 1];
        if (!last) return;
        var line = el('p', 'progress-line'), label = el('label'), box = el('input');
        box.type = 'checkbox';
        label.appendChild(box);
        label.appendChild(document.createTextNode(' I know this'));
        line.appendChild(label);
        line.appendChild(document.createTextNode(' · '));
        line.appendChild(link('../today.html', 'Today\'s practice →'));
        line.appendChild(document.createTextNode(' · '));
        line.appendChild(link('../quiz.html', 'Quiz →'));
        last.insertAdjacentElement('afterend', line);
        var show = function () { box.checked = has(load().known, slug); };
        show();
        box.addEventListener('change', function () {
            var state = load();
            if (box.checked) state.known[slug] = today(); else unmark(state, slug);
            save(state);
            show();                                  // unticked again when it could not be saved
        });
        window.addEventListener('pageshow', show);
        window.addEventListener('storage', show);
        if (!window.IntersectionObserver) return;
        var watch = new IntersectionObserver(function (entries) {
            if (!entries.some(function (e) { return e.isIntersecting; })) return;
            watch.disconnect();
            var state = load();
            state.seen[slug] = today();
            save(state);
        });
        watch.observe(head);
    }

    // ---- the index: how much of today's practice is left, and today's suggestion
    function index() {
        var line = document.getElementById('today'), rest = document.getElementById('practice-left');
        if (!line || !rest || !window.POSTS) return;
        var show = function () {
            var state = load(), s = api.suggestion(state), t = state.today[0] === today() ? state.today : [0, 0, 0], n = PRACTICE - t[1];
            rest.textContent = n <= 0 ? '✓ Done for today, ' + t[2] + ' of ' + t[1] + ' right' : t[1] ? n + (n === 1 ? ' question' : ' questions') + ' left' : PRACTICE + ' questions, a few minutes';
            line.textContent = '';
            if (s) { line.appendChild(el('strong', null, 'Read today: ')); line.appendChild(s); }
            line.hidden = !s;
        };
        show();
        window.addEventListener('pageshow', show);
        window.addEventListener('storage', show);
    }

    document.addEventListener('DOMContentLoaded', function () { post(); index(); });
})();
