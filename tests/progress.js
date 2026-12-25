#!/usr/bin/env node
// Tests of docs/progress.js, the logic behind the daily review, the suggestion of the day and the personal reading
// paths, on small examples and on the site's own posts (docs/posts-data.js, docs/recall-data.js).
// Usage: node tests/progress.js
'use strict';
const fs = require('fs');
const path = require('path');
const DOCS = path.join(__dirname, '..', 'docs');
const P = require(path.join(DOCS, 'progress.js'));

const data = name => { const w = {}; new Function('window', fs.readFileSync(path.join(DOCS, name), 'utf8'))(w); return w; };
const { POSTS } = data('posts-data.js'), { RECALL } = data('recall-data.js');
let failed = 0;
const ok = (c, what) => { if (!c) failed++; console.log((c ? 'ok   ' : 'FAIL ') + what); };
const same = (a, b) => JSON.stringify(a) === JSON.stringify(b);
const empty = () => P.parse(null);

// ---- saved progress
ok(same(P.parse('not json'), empty()) && same(P.parse('[1]'), empty()) && same(P.parse('null'), empty()), 'damaged progress is an empty start');
const odd = P.parse(JSON.stringify({ seen: { fft: 3, 'a b': 4, kmp: 'x', '__proto__x': 1 }, known: null, cards: { 'fft/0': [2, 9], 'fft/1': [99, 9], 'fft/x': [1, 1], 'kmp/0': 5 }, done: ['a', 1],
    quiz: { 'fft/0': [1, 2, 0, 9], 'fft/1': [3, 2, 0, 9], 'fft/2': [1, 2, 0], 'kmp/0': [1, 1, 99, 9], x: [1, 1, 1, 9] }, days: { 9: [1, 2], 8: [3, 2], y: [1, 1] }, today: [9, 1, 2] }));
ok(same(odd, { seen: { fft: 3 }, known: {}, cards: { 'fft/0': [2, 9] }, done: [0, 0], quiz: { 'fft/0': [1, 2, 0, 9] }, days: { 9: [1, 2] }, today: [0, 0, 0] }), 'only well-formed entries survive');
ok(P.today(new Date(2026, 11, 24, 0, 1)) === P.today(new Date(2026, 11, 23, 23, 59)) + 1, 'a day begins at local midnight');

// ---- the review: spacing, order and the daily limit
const counts = { a: 3, b: 3, c: 3, d: 3 };
let s = empty();
ok(P.queue(s, counts, 10, 5).length === 0, 'no questions before a post is read');
s.seen = { a: 9, b: 10 }; s.known = { c: 8 };
let q = P.queue(s, counts, 10, 5);
ok(same(q.slice(0, 3), ['b/0', 'a/0', 'c/0']), 'new questions: the first of each post, latest read first');
ok(q.length === 5 && q.every(k => k[0] !== 'd'), 'five questions, none from an unread post');
const gaps = [];
let day = 10;
for (let i = 0; i < 7; i++) { P.grade(s, 'a/0', true, day, counts); gaps.push(s.cards['a/0'][1] - day); day = s.cards['a/0'][1]; }
ok(same(gaps, [3, 7, 16, 35, 80, 80, 80]), 'a remembered question comes back after ' + gaps.slice(0, 5).join(', ') + ' days');
P.grade(s, 'a/0', false, day, counts);
ok(s.cards['a/0'][1] === day + 1, 'a missed one comes back tomorrow');
P.grade(s, 'a/0', true, day + 1, counts);
ok(s.cards['a/0'][1] === day + 4, 'and climbs from the bottom again');

s = empty(); s.seen = { a: 1, b: 1 };
s.cards = { 'a/0': [1, 9], 'b/0': [1, 7], 'b/1': [1, 11] };
q = P.queue(s, counts, 10, 9);
ok(same(q.slice(0, 2), ['b/0', 'a/0']) && !q.includes('b/1'), 'the longest overdue question comes first, one not yet due stays away');
ok(P.left(s, 10) === 5, 'five left at the start of a day');
q.slice(0, 5).forEach(k => P.grade(s, k, true, 10, counts));
ok(P.left(s, 10) === 0 && P.left(s, 11) === 5, 'none left after five answers, five again the next day');

s = empty(); s.seen = { a: 1 };
ok(!P.grade(s, 'a/0', true, 1, counts) && !P.grade(s, 'a/1', false, 1, counts) && !P.grade(s, 'a/2', true, 1, counts), 'one missed question keeps a post from being known');
ok(P.grade(s, 'a/1', true, 2, counts) && s.known.a === 2, 'all three remembered: the post is known');

// a reader who reads a post a day and forgets one answer in five: never more than five a day, and no question lost for long
s = empty();
const order = POSTS.order.filter((_, i) => i % 9 === 0), n = Object.fromEntries(order.map(p => [p, 3]));
let asked = 0, worst = 0, seed = 1;
const rnd = () => (seed = (seed * 48271) % 2147483647) / 2147483647;
for (let d = 1; d <= 400; d++) {
    if (order[d - 1]) s.seen[order[d - 1]] = d;
    const today = P.queue(s, n, d, P.left(s, d));
    if (today.length > 5 || new Set(today).size !== today.length) worst = 1e9;
    today.forEach(k => { if (s.cards[k]) worst = Math.max(worst, d - s.cards[k][1]); P.grade(s, k, rnd() < 0.8, d, n); asked++; });
}
ok(Object.keys(s.cards).length === 3 * order.length && worst <= 60, order.length + ' posts in 400 days: all ' + 3 * order.length + ' questions asked, ' + asked + ' answers, at most ' + worst + ' days late');

// ---- what is known, and what comes next
const before = { b: ['a'], c: ['b'], d: ['a', 'x'] }, all = ['a', 'b', 'c', 'd', 'x', 'y'];
s = empty();
ok(same(P.mark(s, 'c', before, 5).sort(), ['a', 'b', 'c']) && same(P.mark(s, 'b', before, 6), []), 'knowing a post means knowing what it builds on');
ok(same(P.ready(s, all, before), []), 'd is not ready while x is unknown');
P.mark(s, 'x', before, 6);
ok(same(P.ready(s, all, before), ['d']), 'and ready once x is known');
P.unmark(s, 'b');
ok(!P.has(s.known, 'b') && P.has(s.known, 'c') && same(P.ready(s, all, before), ['b', 'd']), 'unmarking takes back that post only');

s = empty();
ok(['a', 'x'].includes(P.suggest(s, all, before, 3)), 'a new reader is sent to a post that others build on');
s.seen = { a: 1 };
ok(P.suggest(s, all, before, 3) === 'b', 'then to one that builds on what was read');
s.seen = Object.fromEntries(all.map(p => [p, 1]));
ok(P.suggest(s, all, before, 3) === null, 'and nowhere once everything is read');

// ---- the site's own posts
ok(POSTS.order.length === Object.keys(POSTS.titles).length && POSTS.order.every(p => POSTS.questions[p] === RECALL[p].length && RECALL[p].every(x => x.length === 2)), POSTS.order.length + ' posts, each with its questions and answers');
const first = new Set();
for (let d = 1; d <= 60; d++) first.add(P.suggest(empty(), POSTS.order, POSTS.before, d));
ok(first.size > 12, 'a new reader gets ' + first.size + ' different suggestions in 60 days');
s = empty();
let steps = 0, bad = 0;
for (let d = 1; ; d++) {                             // following the suggestion every day reads every post, never before what it builds on
    const p = P.suggest(s, POSTS.order, POSTS.before, d);
    if (p === null) break;
    if ((POSTS.before[p] || []).some(f => !P.isRead(s, f))) bad++;
    const again = P.suggest(Object.assign(empty(), { seen: Object.assign({}, s.seen) }), POSTS.order, POSTS.before, d);
    if (again !== p) bad++;
    s.seen[p] = d; steps++;
}
ok(steps === POSTS.order.length && bad === 0, 'following the suggestions reads all ' + steps + ' posts, each after what it builds on');

console.log(failed ? failed + ' check(s) failed' : 'progress: all checks passed');
process.exit(failed ? 1 : 0);
