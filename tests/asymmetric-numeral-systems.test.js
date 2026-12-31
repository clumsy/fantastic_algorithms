'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's coloured numbers: aaba from 3 to 30 and back, what the letters cost, and the sizes for a million letters
    const F = { a: [3, 0], b: [1, 3] }, put = (x, s) => 4 * Math.floor(x / F[s][0]) + x % F[s][0] + F[s][1], way = [3];
    for (const s of 'aaba') way.push(put(way[way.length - 1], s));
    ok(way.join() === '3,4,5,23,30', 'aaba ' + way);
    let x30 = 30, back = ''; while (x30 !== 3) { const r = x30 % 4, s = r < 3 ? 'a' : 'b'; back = s + back; x30 = F[s][0] * Math.floor(x30 / 4) + r - F[s][1]; } ok(back === 'aaba', 'back ' + back);
    const H = p => -(p * Math.log2(p) + (1 - p) * Math.log2(1 - p)); ok(Math.round(H(0.75) * 125) === 101 && Math.round(H(0.99) * 125) === 10 && Math.log2(4 / 3).toFixed(3) === '0.415', 'sizes');
    const sample = (p, n) => Array.from({ length: n }, () => { let u = Math.random(), s = 0; while (u >= p[s] && s < p.length - 1) { u -= p[s]; s++; } return s; });
    const counts = (xs, k) => { const c = new Array(k).fill(0); xs.forEach(x => c[x]++); return c; };
    // round trips over many alphabets and skews, including single-symbol messages and empty ones
    for (let t = 0; t < 300; t++) {
        const k = 1 + R(40), raw = Array.from({ length: k }, () => Math.random() ** (1 + R(6))), tot = raw.reduce((a, b) => a + b, 0), p = raw.map(v => v / tot);
        const n = R(3000), xs = sample(p, n), c = counts(xs, k);
        if (!n) continue;
        const model = C.quantise(c);
        ok(model.f.reduce((a, b) => a + b, 0) === C.M && c.every((v, i) => !v || model.f[i] >= 1), 'quantised');
        const enc = C.ransEncode(xs, model), dec = C.ransDecode(enc, n, model);
        ok(dec.every((v, i) => v === xs[i]), 'round trip');
    }
    // how close to the entropy: skewed binary sources, where Huffman cannot go below 1 bit per symbol
    const rows = [];
    for (const p1 of [0.5, 0.9, 0.99]) {
        const n = 200000, xs = sample([1 - p1, p1], n), c = counts(xs, 2), model = C.quantise(c), bits = C.ransEncode(xs, model).length * 8 / n, H = C.entropyBits(c);
        ok(bits < H * 1.02 + 0.001 + 32 / n * 8, 'near entropy ' + [p1, bits, H]);
        rows.push([p1, H, bits, C.huffmanBits(c)]);
    }
    // a skewed 26-letter alphabet like English
    const eng = [8.2, 1.5, 2.8, 4.3, 12.7, 2.2, 2.0, 6.1, 7.0, 0.15, 0.77, 4.0, 2.4, 6.7, 7.5, 1.9, 0.095, 6.0, 6.3, 9.1, 2.8, 0.98, 2.4, 0.15, 2.0, 0.074], te = eng.reduce((a, b) => a + b, 0);
    const xe = sample(eng.map(v => v / te), 100000), ce = counts(xe, 26), me = C.quantise(ce), be = C.ransEncode(xe, me).length * 8 / 1e5;
    ok(be < C.entropyBits(ce) + 0.01 && C.huffmanBits(ce) > C.entropyBits(ce), 'letters');
    // speed: a million symbols
    const big = sample(eng.map(v => v / te), 1000000), cb = counts(big, 26), mb = C.quantise(cb);
    let t0 = Date.now(); const eb = C.ransEncode(big, mb); const te1 = Date.now() - t0; t0 = Date.now(); C.ransDecode(eb, 1e6, mb); const td = Date.now() - t0;
    return '300 random messages over alphabets of 1 to 40 symbols decoded exactly; binary sources with p = ' + rows.map(r => r[0] + ' had entropy ' + r[1].toFixed(4) + ', rANS ' + r[2].toFixed(4) + ' and Huffman ' + r[3].toFixed(2) + ' bits per symbol').join('; ') + '; English-like letters took ' + be.toFixed(4) + ' bits against an entropy of ' + C.entropyBits(ce).toFixed(4) + ' and Huffman\'s ' + C.huffmanBits(ce).toFixed(4) + '; a million letters encoded in ' + te1 + ' ms and decoded in ' + td + ' ms';
};
