#!/usr/bin/env node
// Runs every post's demo code (the block between "// BEGIN core" and
// "// END core" in docs/<post>/index.html) against tests/<post>.test.js.
// Usage: node tests/run.js [post ...]
'use strict';
const fs = require('fs');
const path = require('path');

const ROOT = path.join(__dirname, '..');
const DOCS = fs.existsSync(path.join(ROOT, 'docs', 'index.html')) ? path.join(ROOT, 'docs') : ROOT;

// small seeded generator so statistical tests are reproducible
function rng(seed) {
    let s = seed >>> 0;
    return () => {
        s = (s + 0x6d2b79f5) >>> 0;
        let t = s;
        t = Math.imul(t ^ (t >>> 15), t | 1);
        t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
        return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
    };
}

function loadCore(slug) {
    const html = fs.readFileSync(path.join(DOCS, slug, 'index.html'), 'utf8');
    const m = html.match(/\/\/ BEGIN core\n([\s\S]*?)\/\/ END core/);
    if (!m) return null;
    const names = [...m[1].matchAll(/^(?:function\*?|class|const|let|var)\s+([A-Za-z_$][\w$]*)/gm)].map(x => x[1]);
    return new Function(m[1] + '\nreturn {' + names.join(', ') + '};')();
}

function postsFromIndex() {
    const html = fs.readFileSync(path.join(DOCS, 'index.html'), 'utf8');
    return [...html.matchAll(/<li><a href="([^"/]+)\/index.html"/g)].map(x => x[1]);
}

const only = process.argv.slice(2);
const posts = only.length ? only : postsFromIndex();
let failed = 0;
for (const slug of posts) {
    const testFile = path.join(__dirname, slug + '.test.js');
    const t0 = Date.now();
    try {
        const core = loadCore(slug);
        if (!core) throw new Error('no "// BEGIN core" block in docs/' + slug + '/index.html');
        if (!fs.existsSync(testFile)) throw new Error('missing tests/' + slug + '.test.js');
        const random = rng(20240601);
        const saved = Math.random;
        Math.random = random;                       // cores that default to Math.random become deterministic
        try {
            const note = require(testFile)(core, { rng, R: n => Math.floor(random() * n) });
            console.log('ok   ' + slug + ' (' + (Date.now() - t0) + ' ms)' + (note ? ' - ' + note : ''));
        } finally {
            Math.random = saved;
        }
    } catch (e) {
        failed++;
        console.log('FAIL ' + slug + ': ' + (e && e.message ? e.message : e));
    }
}
console.log(posts.length - failed + ' of ' + posts.length + ' posts passed');
process.exit(failed ? 1 : 0);
