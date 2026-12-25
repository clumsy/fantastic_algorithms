#!/usr/bin/env node
// Tests of docs/quiz.js, the logic of the quiz, on all of its questions (docs/uses-data.js).
// Usage: node tests/quiz.js
'use strict';
const fs = require('fs');
const path = require('path');
const DOCS = path.join(__dirname, '..', 'docs');
const Q = require(path.join(DOCS, 'quiz.js'));

const w = {};
for (const name of ['posts-data.js', 'uses-data.js']) new Function('window', fs.readFileSync(path.join(DOCS, name), 'utf8'))(w);
const data = { USES: w.USES, NEAR: w.NEAR, TOPICS: w.TOPICS, NAMES: w.NAMES, titles: w.POSTS.titles };
let failed = 0, seed = 1;
const ok = (c, what) => { if (!c) failed++; console.log((c ? 'ok   ' : 'FAIL ') + what); };
const random = () => { seed = Math.imul(seed, 48271) >>> 0; seed %= 2147483647; return seed / 2147483647; };

const posts = Object.keys(data.USES), keys = posts.flatMap(s => data.USES[s].map((_, i) => s + '/' + i));
ok(posts.length === w.POSTS.order.length && posts.every(s => data.USES[s].length >= 4), keys.length + ' questions, at least four about each of ' + posts.length + ' posts');

// ---- four answers
let bad = [], close = 0;
for (const key of keys) for (let k = 0; k < 5; k++) {
    const right = key.split('/')[0], o = Q.options(data, key, random);
    if (o.length !== 4 || new Set(o).size !== 4 || !o.includes(right) || o.some(s => s !== right && Q.judge(data, key, s) !== 'no')) bad.push(key);
    if (o.some(s => s !== right && data.NEAR[right].includes(s))) close++;
}
ok(!bad.length, 'four different answers, exactly one of them right ' + bad.slice(0, 5));
ok(close > 0.8 * 5 * keys.length, 'mostly with a neighbour among the wrong ones: ' + Math.round(100 * close / (5 * keys.length)) + '%');
const places = [0, 0, 0, 0];
for (let k = 0; k < 4000; k++) places[Q.options(data, keys[k % keys.length], random).indexOf(keys[k % keys.length].split('/')[0])]++;
ok(places.every(n => n > 850 && n < 1150), 'the right one is in every place equally often: ' + places.join(', '));

// ---- the order of the questions
const deck = Q.deck(data, posts, random);
ok(deck.length === keys.length && new Set(deck).size === keys.length, 'every question once');
ok(new Set(deck.slice(0, posts.length).map(k => k.split('/')[0])).size === posts.length, 'and every post once before any comes twice');
ok(Q.deck(data, ['kmp'], random).every(k => k.startsWith('kmp/')), 'only about the chosen posts');

// ---- typing a name
const first = t => Q.find(data, t, 8)[0], all = t => Q.find(data, t, 8);
ok(!all('').length && !all('  ').length && !all('?').length, 'nothing is offered before something is typed');
const unfound = posts.filter(s => !Q.find(data, data.titles[s], 8).includes(s));
ok(!unfound.length, 'every post is found by its title ' + unfound);
const lost = posts.filter(s => !Q.find(data, s.replace(/-/g, ' '), 20).includes(s));
ok(!lost.length, 'and by its address ' + lost);
const want = { bfs: 'bfs-dfs', dsu: 'union-find', mst: 'minimum-spanning-tree', scc: 'tarjan-scc', lca: 'lowest-common-ancestor', crt: 'chinese-remainder', gcd: 'extended-euclid',
    'modular inv': 'modular-inverse', 'modulo inverse': 'modular-inverse', 'dijkstras': 'dijkstra', "Dijkstra's": 'dijkstra', 'a*': 'a-star', prufer: 'prufer-code', 'Prüfer': 'prufer-code',
    knapsack: 'dynamic-programming', kadane: 'maximum-subarray', '2-sat': 'two-sat', 'segment tree': 'segment-tree', 'priority queue': 'binary-heap' };
const wrong = Object.keys(want).filter(t => !all(t).includes(want[t]));
ok(!wrong.length, 'by short and other names too ' + wrong.map(t => t + ' -> ' + all(t)));
ok(first('fen') === 'fenwick-tree' && first('kmp') === 'kmp' && first('min') !== undefined && all('t').length === 8, 'the closest names come first, and at most eight');

// ---- judging
ok(Q.judge(data, 'modular-inverse/0', 'modular-inverse') === 'best' && Q.judge(data, 'modular-inverse/0', 'extended-euclid') === 'also' && Q.judge(data, 'modular-inverse/0', 'kmp') === 'no', 'another post that solves it counts as right');

console.log(failed ? failed + ' failed' : 'quiz: all checks passed');
process.exit(failed ? 1 : 0);
