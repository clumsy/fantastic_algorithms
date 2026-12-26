#!/usr/bin/env node
// Tests of docs/quiz.js, the logic of the quiz, on all of its questions (docs/uses-data.js).
// Usage: node tests/quiz.js
'use strict';
const fs = require('fs');
const path = require('path');
const DOCS = path.join(__dirname, '..', 'docs');
const Q = require(path.join(DOCS, 'quiz.js')), N = require(path.join(DOCS, 'names.js'));

const w = {};
for (const name of ['posts-data.js', 'uses-data.js']) new Function('window', fs.readFileSync(path.join(DOCS, name), 'utf8'))(w);
const data = { USES: w.USES, NEAR: w.NEAR, TOPICS: w.TOPICS };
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

// a reader who knows nothing and picks the answer with the most words of the question must not get far
const SMALL = new Set('and for from how into its per the with without which what can are that you not any all one two three'.split(' '));
const ENDS = ['isation', 'ization', 'ations', 'ation', 'ings', 'ing', 'ies', 'ied', 'ers', 'er', 'ed', 'es', 's', 'e', 'y'];
const stem = x => { const e = ENDS.find(e => x.endsWith(e) && x.length - e.length >= 3); return e ? x.slice(0, -e.length) : x; };
const words = t => new Set((t.replace(/\$[^$]*\$/g, ' ').toLowerCase().replace(/['\u2019]s/g, '').match(/[a-z0-9]{3,}/g) || []).filter(x => !SMALL.has(x)).map(stem));
const inTitle = Object.fromEntries(posts.map(s => [s, [...words(w.POSTS.titles[s])]]));
let guessed = 0;
const given = keys.filter(key => {
    const q = words(Q.use(data, key)[0]), right = key.split('/')[0];
    let hits = 0;
    for (let k = 0; k < 30; k++) {
        const o = Q.options(data, key, random), n = o.map(s => inTitle[s].filter(x => q.has(x)).length), most = Math.max(...n);
        if (n[o.indexOf(right)] === most) hits += 1 / n.filter(x => x === most).length;
    }
    guessed += hits / 30;
    return hits / 30 > 0.6;
});
ok(!given.length && guessed < 0.27 * keys.length, 'matching words with the titles is right ' + Math.round(100 * guessed / keys.length) + '% of the time, like guessing ' + given.slice(0, 5));

// a word that the question hints at must not stand in the right title alone
const alone = keys.filter(key => { for (let k = 0; k < 10; k++) { const o = Q.options(data, key, random); if ((Q.use(data, key)[3] || []).some(twins => !twins.some(s => o.includes(s)))) return true; } });
const hinted = keys.filter(key => Q.use(data, key)[3]), root = s => /square root/i.test(w.POSTS.titles[s]);
ok(hinted.length > 50 && !alone.length, 'where a question hints at a word of the title, another answer has it too: ' + hinted.length + ' questions ' + alone.slice(0, 5));
ok(['square-roots-mod-p/0', 'square-roots-mod-p/2', 'mo-algorithm/2'].every(key => Q.options(data, key, random).filter(root).length > 1), 'as with square roots');
const formula = keys.filter(key => /\\sqrt|\\log|O\(/.test(Q.use(data, key)[0]));
ok(!formula.length, 'and sizes are numbers, not formulas ' + formula.slice(0, 5));

// ---- the order of the questions
const deck = Q.deck(data, posts, random);
ok(deck.length === keys.length && new Set(deck).size === keys.length, 'every question once');
ok(new Set(deck.slice(0, posts.length).map(k => k.split('/')[0])).size === posts.length, 'and every post once before any comes twice');
ok(Q.deck(data, ['kmp'], random).every(k => k.startsWith('kmp/')), 'only about the chosen posts');

// ---- remembering the answers
const P = require(path.join(DOCS, 'progress.js')), S = P.STEPS, st = P.parse(null), k0 = 'kmp/0', k1 = 'kmp/1';
ok(Q.grade(st, k0, true, 100, S) && Q.grade(st, k1, false, 100, S) && String(st.quiz[k0]) === [1, 1, 1, 100 + S[1]].join() && String(st.quiz[k1]) === [0, 1, 0, 101].join(), 'a known question comes back in ' + S[1] + ' days, a missed one tomorrow');
ok(!Q.grade(st, k1, true, 100, S) && String(st.quiz[k1]) === [0, 1, 0, 101].join() && String(st.days[100]) === '1,2', 'only the first answer of a day counts');
ok(Q.grade(st, k1, true, 101, S) && String(st.quiz[k1]) === [1, 2, 1, 101 + S[1]].join() && Q.grade(st, k0, true, 120, S) && st.quiz[k0][3] === 120 + S[2], 'the next day it counts again, and the gaps grow');
ok(String(P.parse(JSON.stringify(st)).quiz[k0]) === String(st.quiz[k0]) && String(P.parse(JSON.stringify(st)).days[101]) === '1,1', 'the scores survive saving and loading');
ok(String(Q.lately(st.days, 120, 1)) === '1,1' && String(Q.lately(st.days, 120, 20)) === '2,2' && String(Q.lately(st.days, 120, 30)) === '3,4', 'counted by day');
Q.grade(st, 'fft/0', true, 131, S);
ok(!st.days[100] && !st.days[101] && st.days[120], 'single days are forgotten after a month');
const table = Q.scores(data, st.quiz), strings = table.find(r => r.topic === 'strings');
ok(strings.right === 3 && strings.asked === 4 && strings.known === 2 && strings.total === posts.filter(s => data.TOPICS[s].includes('strings')).reduce((n, s) => n + data.USES[s].length, 0) && table[0] === strings, 'and by topic, the weakest first');
const later = P.parse(null); later.quiz = { 'kmp/0': [1, 1, 1, 90], 'kmp/1': [0, 1, 0, 80], 'kmp/2': [1, 1, 3, 400] };
const next = Q.deck(data, posts, random, later.quiz, 100);
ok(next[0] === 'kmp/1' && next[1] === 'kmp/0' && next[next.length - 1] === 'kmp/2' && next.length === keys.length && new Set(next).size === keys.length, 'what is due is asked first, what has time last');

// ---- typing a name
const first = t => N.find(w.POSTS, t, 8)[0], all = t => N.find(w.POSTS, t, 8);
ok(!all('').length && !all('  ').length && !all('?').length, 'nothing is offered before something is typed');
const unfound = posts.filter(s => !N.find(w.POSTS, w.POSTS.titles[s], 8).includes(s));
ok(!unfound.length, 'every post is found by its title ' + unfound);
const lost = posts.filter(s => !N.find(w.POSTS, s.replace(/-/g, ' '), 20).includes(s));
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
