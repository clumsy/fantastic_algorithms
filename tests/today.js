#!/usr/bin/env node
// Tests of docs/today.js: which questions the daily practice asks, on the site's own posts.
// Usage: node tests/today.js
'use strict';
const fs = require('fs');
const path = require('path');
const DOCS = path.join(__dirname, '..', 'docs');
const { plan } = require(path.join(DOCS, 'today.js')), P = require(path.join(DOCS, 'progress.js'));

const w = {};
for (const name of ['posts-data.js', 'uses-data.js']) new Function('window', fs.readFileSync(path.join(DOCS, name), 'utf8'))(w);
const data = { USES: w.USES, TOPICS: w.TOPICS, questions: w.POSTS.questions }, posts = w.POSTS.order;
let failed = 0, seed = 7;
const ok = (c, what) => { if (!c) failed++; console.log((c ? 'ok   ' : 'FAIL ') + what); };
const random = () => { seed = Math.imul(seed, 48271) >>> 0; seed %= 2147483647; return seed / 2147483647; };
const post = q => q.key.split('/')[0], topic = t => q => w.TOPICS[post(q)].includes(t);

let s = P.parse(null), day = 100, list = plan(s, data, day, 10, random);
ok(list.length === 10 && list.every(q => q.kind === 'quiz') && new Set(list.map(post)).size === 10, 'a new reader gets ten quiz questions about ten posts');
ok(plan(s, data, day, 0, random).length === 0 && plan(s, data, day, 3, random).length === 3, 'as many as are left for the day');

s.seen = { kmp: 99, dijkstra: 100, fft: 98 };
list = plan(s, data, day, 10, random);
ok(list.filter(q => q.kind === 'recall').length && ['kmp', 'dijkstra', 'fft'].every(p => list.some(q => post(q) === p)) && new Set(list.map(post)).size === 10, 'after reading, questions about the read posts, one about each');
ok(list.every(q => q.kind === 'quiz' || post(q) in s.seen), 'review questions only about posts that were read');

s.cards = { 'kmp/0': [1, 90], 'kmp/1': [1, 300], 'dijkstra/2': [0, 100], 'rsa/0': [1, 80] };
s.quiz = { 'kmp/3': [0, 1, 0, 95], 'two-sat/1': [1, 1, 1, 101], 'gone/0': [1, 1, 1, 1], 'kmp/99': [1, 1, 1, 1] };
list = plan(s, data, day, 10, random);
const due = list.slice(0, 3).map(q => q.kind + ' ' + q.key);
ok(due.join() === 'quiz kmp/3,recall dijkstra/2,recall kmp/0', 'what is due comes first, from both: what was missed, then the rest, the longest overdue ahead');
ok(list.length === 10 && !list.some(q => /^(rsa|gone)\//.test(q.key) || q.key === 'kmp/99' || q.key === 'two-sat/1'), 'nothing unread, unknown or not due yet');
ok(plan(s, data, day, 2, random).length === 2, 'and never more than asked for');

s = P.parse(null);
s.seen = { kmp: 90 };
s.cards = { 'kmp/0': [0, 100] };
s.quiz = { 'kmp/3': [1, 1, 1, 100] };
list = plan(s, data, day, 10, random);
ok(list.slice(0, 2).map(q => q.kind + ' ' + q.key).join() === 'quiz kmp/3,recall kmp/0', 'but a quiz question before a review question that names its answer');

s = P.parse(null);
for (const p of posts.filter(p => w.TOPICS[p].includes('strings')).slice(0, 5)) s.quiz[p + '/0'] = [0, 1, 0, 200];
for (const p of posts.filter(p => w.TOPICS[p].includes('graphs')).slice(0, 5)) s.quiz[p + '/0'] = [1, 1, 1, 200];
list = plan(s, data, day, 10, random);
ok(list.every(topic('strings')) , 'new questions come from the weakest topic: ' + list.filter(topic('strings')).length + ' of 10 about strings');

// a month of practice: everything stays within the plan, and missed questions come back
s = P.parse(null);
const Q = require(path.join(DOCS, 'quiz.js'));
let asked = 0, missed = [], lost = 0, back = 0, twice = 0;
for (day = 200; day < 230; day++) {
    s.seen[posts[day % posts.length]] = day;
    const today = plan(s, data, day, 10, random), keys = new Set(today.map(q => q.kind + q.key));
    if (keys.size !== today.length) twice++;
    for (const k of missed) if (keys.has(k)) back++; else lost++;
    missed = [];
    for (const q of today) {
        asked++;
        const knew = random() < 0.7;
        if (!knew) missed.push(q.kind + q.key);
        if (q.kind === 'recall') P.grade(s, q.key, knew, day, data.questions); else Q.grade(s, q.key, knew, day, P.STEPS);
    }
}
ok(asked === 300 && !twice && back > 50 && !lost, 'a month of ten a day: ' + asked + ' questions, and all ' + back + ' that were missed came back the next day');

console.log(failed ? failed + ' failed' : 'today: all checks passed');
process.exit(failed ? 1 : 0);
