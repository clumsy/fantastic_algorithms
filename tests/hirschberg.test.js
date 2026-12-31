'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const word = (n, k) => Array.from({ length: n }, () => 'abcdefgh'[R(k)]).join('');
    for (let t = 0; t < 3000; t++) {
        const a = word(R(14), 1 + R(4)), b = word(R(14), 1 + R(4));
        const P = C.hirschberg(a, b), D = C.editTable(a, b)[a.length][b.length];
        ok(P.map(p => p[0]).join('').replace(/-/g, '') === a && P.map(p => p[1]).join('').replace(/-/g, '') === b, 'the alignment spells both strings ' + a + ' ' + b);
        ok(P.every(([x, y]) => x !== '-' || y !== '-'), 'no empty column');
        ok(C.alignmentCost(P) === D, 'optimal for ' + a + ' / ' + b + ': ' + C.alignmentCost(P) + ' vs ' + D);
        ok(C.lastRow(a, b).every((v, j) => v === C.editTable(a, b)[a.length][j]), 'last row');
    }
    // every split is on an optimal path: forward + backward cost equals the whole distance
    const a = 'AGTACGCATGCATTCAGGTACA', b = 'TATGCGCAGTCATCAGTACG', D = C.editTable(a, b)[a.length][b.length];
    let splits = 0;
    C.hirschberg(a, b, s => { splits++; if (s.r0 === 0 && s.c0 === 0 && s.r1 === a.length) ok(s.cost === D, 'top split cost'); });
    // long strings: two rows only, and the same distance
    const x = word(2000, 4), y = word(1800, 4), P = C.hirschberg(x, y);
    ok(C.alignmentCost(P) === C.lastRow(x, y)[y.length], 'long');
    {
    // the post's two words: where STREAM is cut, and the two changes
    const cuts = [], al = C.hirschberg('TEAM', 'STREAM', x => cuts.push(x)); ok(cuts[0].mid === 2 && cuts[0].k === 4 && C.alignmentCost(al) === 2 && al.map(p => p[0]).join('') === '-T-EAM' && al.map(p => p[1]).join('') === 'STREAM', 'team and stream');
    }
    return 'alignments of 3000 random pairs are optimal; ' + a.length + ' x ' + b.length + ' takes ' + splits + ' splits, distance ' + D;
};
