#!/usr/bin/env node
// Tests of docs/map.js: the drawing of the way to one post, for every post of the site, at the widths of a phone and a desk.
// Usage: node tests/map.js
'use strict';
const fs = require('fs');
const path = require('path');
const DOCS = path.join(__dirname, '..', 'docs');
const { layout } = require(path.join(DOCS, 'map.js')), P = require(path.join(DOCS, 'progress.js'));

const w = {};
new Function('window', fs.readFileSync(path.join(DOCS, 'posts-data.js'), 'utf8'))(w);
const { order, titles, before } = w.POSTS, posts = order.filter(s => before[s]);
let failed = 0;
const ok = (c, what) => { if (!c) failed++; console.log((c ? 'ok   ' : 'FAIL ') + what); };

// the points of an arrow: straight lines and curves, as the drawing writes them
function points(d) {
    const out = [], n = d.match(/[MLC]|-?[\d.]+/g);
    for (let i = 0; i < n.length;) {
        const c = n[i++], take = k => { const v = n.slice(i, i + k).map(Number); i += k; return v; };
        if (c === 'C') {
            const [ax, ay] = out[out.length - 1], [bx, by, cx, cy, x, y] = take(6);
            for (let k = 1; k <= 20; k++) {
                const t = k / 20, u = 1 - t;
                out.push([u * u * u * ax + 3 * u * u * t * bx + 3 * u * t * t * cx + t * t * t * x, u * u * u * ay + 3 * u * u * t * by + 3 * u * t * t * cy + t * t * t * y]);
            }
        } else {
            const [x, y] = take(2), last = out[out.length - 1];
            if (c === 'L' && last) for (let k = 1; k < 10; k++) out.push([last[0] + (x - last[0]) * k / 10, last[1] + (y - last[1]) * k / 10]);
            out.push([x, y]);
        }
    }
    return out;
}

for (const width of [300, 343, 700]) {
    const bad = { wide: [], overlap: [], up: [], through: [], missing: [], text: [] };
    let crossings = 0, tallest = 0, most = '';
    for (const s of posts) {
        const members = [s, ...P.ancestors(s, before)], p = layout(s, members, titles, before, width), boxes = Object.entries(p.boxes);
        if (p.width > width + 16 || boxes.some(([, b]) => b.x < 0 || b.x + b.w > p.width || b.y < 0 || b.y + b.h > p.height)) bad.wide.push(s);
        if (boxes.length !== members.length || p.arrows.length !== members.reduce((n, m) => n + (before[m] || []).length, 0)) bad.missing.push(s);
        boxes.forEach(([a, A], i) => boxes.slice(0, i).forEach(([b, B]) => {
            if (A.x < B.x + B.w + 8 && B.x < A.x + A.w + 8 && A.y < B.y + B.h + 8 && B.y < A.y + A.h + 8) bad.overlap.push(`${s}: ${a} ${b}`);
        }));
        for (const a of p.arrows) {
            if (p.boxes[a.from].y + p.boxes[a.from].h >= p.boxes[a.to].y) bad.up.push(`${s}: ${a.from} ${a.to}`);
            for (const [x, y] of points(a.d)) {
                const hit = boxes.find(([, b]) => x > b.x + 1 && x < b.x + b.w - 1 && y > b.y + 1 && y < b.y + b.h - 1);
                if (hit) { bad.through.push(`${s}: ${a.from} to ${a.to} through ${hit[0]}`); break; }
            }
        }
        for (const [m, b] of boxes) if (b.lines.join(' ').replace(/- /g, '-') !== titles[m].replace(/- /g, '-') || b.lines.some(l => l.length * 6.6 > b.w + 4)) bad.text.push(`${s}: ${m}`);
        crossings += p.crossings;
        if (p.height > tallest) { tallest = p.height; most = s; }
    }
    const say = list => list.length ? ': ' + list.length + ', ' + list.slice(0, 3).join('; ') : '';
    ok(!bad.missing.length, `${width} wide: the way to each of ${posts.length} posts has every post and arrow` + say(bad.missing));
    ok(!bad.wide.length, '  and fits' + say(bad.wide));
    ok(!bad.overlap.length, '  no two posts touch' + say(bad.overlap));
    ok(!bad.up.length, '  every arrow points down' + say(bad.up));
    ok(!bad.through.length, '  and passes through no other post' + say(bad.through));
    ok(!bad.text.length, '  the titles fit their boxes' + say(bad.text));
    ok(crossings <= 40 && tallest < 1000, `  arrows cross ${crossings} times in all, and the tallest drawing, ${most}, is ${tallest} high`);
}

console.log(failed ? failed + ' failed' : 'map: all checks passed');
process.exit(failed ? 1 : 0);
