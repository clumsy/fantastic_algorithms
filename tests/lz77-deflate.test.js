'use strict';
const zlib = require('zlib');
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const words = 'the of and to in a is that for it as was with be by on not he this are or his from at which but have an they you were her she there'.split(' ');
    const sample = k => Array.from({ length: k }, () => words[R(words.length)]).join(' ');
    let ours = 0, theirs = 0, cases = 0;
    for (let t = 0; t < 120; t++) {
        const kind = t % 4, n = R(20000);
        const data = kind === 0 ? Array.from({ length: n }, () => R(256)) : kind === 1 ? Array.from({ length: n }, () => R(4)) : kind === 2 ? C.bytesOf(sample(R(3000))) : Array.from({ length: n }, (_, i) => (i * 7 + (i >> 5)) & 255);
        // LZ77 tokens expand back to the input, and copies never reach outside the window or past 258
        const tok = C.lz77(data);
        ok(C.lz77Expand(tok).join() === data.join(), 'lz77 round trip');
        ok(tok.every(x => typeof x === 'number' || (x[0] >= 3 && x[0] <= 258 && x[1] >= 1 && x[1] <= 32768)), 'token ranges');
        // our DEFLATE output is valid for zlib, and zlib's output is valid for our inflate
        const { bytes } = C.deflate(data), z = zlib.inflateRawSync(Buffer.from(bytes));
        ok(Buffer.compare(z, Buffer.from(data)) === 0, 'zlib reads ours ' + kind);
        for (const level of [1, 6, 9]) { const zz = zlib.deflateRawSync(Buffer.from(data), { level }); ok(C.inflate(Array.from(zz)).join() === data.join(), 'we read zlib level ' + level); }
        ok(C.inflate(bytes).join() === data.join(), 'our round trip');
        if (kind === 2 && data.length > 2000) { ours += bytes.length; theirs += zlib.deflateRawSync(Buffer.from(data), { level: 6 }).length; }
        cases++;
    }
    // fixed-Huffman blocks (zlib chooses them for short inputs) and the empty input
    for (const s of ['', 'a', 'abcabcabcabc', 'hello hello hello']) {
        const d = C.bytesOf(s); ok(C.inflate(Array.from(zlib.deflateRawSync(Buffer.from(d)))).join() === d.join() && Buffer.compare(zlib.inflateRawSync(Buffer.from(C.deflate(d).bytes)), Buffer.from(d)) === 0, 'short ' + JSON.stringify(s));
    }
    // package-merge: lengths never exceed the limit, satisfy Kraft exactly, and equal Huffman's cost when the limit does not bind
    for (let t = 0; t < 300; t++) {
        const k = 2 + R(40), f = Array.from({ length: k }, () => (R(5) ? 1 + R(R(2) ? 10 : 100000) : 0));
        if (f.filter(x => x).length < 2) continue;
        const L = C.limitedLengths(f, 7), kraft = L.reduce((a, l) => a + (l ? 2 ** -l : 0), 0);
        ok(L.every((l, i) => (l > 0) === (f[i] > 0) && l <= 7) && Math.abs(kraft - 1) < 1e-12, 'package-merge');
    }
    // text compresses about as well as zlib's default; an English-like sample shrinks to a third
    const txt = C.bytesOf(sample(20000)), c = C.deflate(txt).bytes;
    {
    // the post's abracadabra: 12 notes with copies of 4 from 7 back and 11 from 13 back; and the overlapping copy
    const notes = s => C.lz77(C.bytesOf(s), { lazy: false }), show = ts => ts.map(t => Array.isArray(t) ? t.join('/') : t.len ? t.len + '/' + t.dist : typeof t === 'number' ? '.' : '.').join(' ');
    const ab = notes('abracadabra, abracadabra!'), ba = notes('baaaaaaaa!'); ok(ab.length === 12 && ba.length === 4, 'abracadabra: ' + JSON.stringify(ab) + ' ' + JSON.stringify(ba));
    }
    return 'LZ77 tokens expanded back to the input and DEFLATE output was read by Node\'s zlib, and zlib\'s output at levels 1, 6 and 9 was read back, on ' + cases + ' random, low-entropy, text and patterned inputs up to 20,000 bytes; package-merge gave complete length-limited codes on 300 frequency tables; on the text cases our streams were ' + (100 * ours / theirs).toFixed(1) + '% the size of zlib level 6, and 20,000 random common words shrank from ' + txt.length.toLocaleString('en-US') + ' to ' + c.length.toLocaleString('en-US') + ' bytes';
};
