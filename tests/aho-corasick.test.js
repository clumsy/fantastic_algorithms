'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const word = (n, k) => Array.from({ length: n }, () => 'abc'[R(k)]).join('');
    for (let t = 0; t < 400; t++) {
        const pats = Array.from({ length: 1 + R(8) }, () => word(1 + R(5), 1 + R(3)));
        const text = word(R(60), 3);
        const ac = new C.AhoCorasick(pats);
        const got = ac.search(text).map(([e, i]) => e + ':' + pats[i]).sort();
        const want = [];
        const seen = new Set();
        pats.forEach(p => { if (seen.has(p)) return; seen.add(p); for (let s = 0; s + p.length <= text.length; s++) if (text.startsWith(p, s)) want.push((s + p.length - 1) + ':' + p); });
        ok(got.join() === want.sort().join(), 'matches for ' + pats + ' in ' + text);
    }
    const ac = new C.AhoCorasick(['he', 'she', 'his', 'hers']);
    const hits = ac.search('ushers').map(([e, i]) => e + ':' + ac.patterns[i]);
    ok(hits.join() === '3:she,3:he,5:hers', 'ushers ' + hits);
    // linear: 1000 patterns, a long text
    const pats = Array.from({ length: 1000 }, () => word(12, 3));
    const text = word(200000, 2), big = new C.AhoCorasick(pats), n = big.search(text).length;
    return 'trie of 1,000 patterns: ' + big.next.length.toLocaleString() + ' nodes; ' + n.toLocaleString() + ' matches in 200,000 characters';
};
