'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's message "bac", back from 0.77, and what 0.3 stands for
    const from = (x, n) => { let s = ''; for (; n--;) { const k = x < 0.6 ? 0 : x < 0.9 ? 1 : 2, at = [0, 0.6, 0.9][k], w = [0.6, 0.3, 0.1][k]; s += 'abc'[k]; x = (x - at) / w; } return s; };
    ok(from(0.77, 3) === 'bac' && from(0.3, 3) === 'aab' && (0.17 / 0.3).toFixed(3) === '0.567' && Math.log2(1 / 0.6).toFixed(2) === '0.74' && Math.log2(10).toFixed(1) === '3.3', 'bac');
    let n = 0, worstOver = 0;
    // static model: round trip, and the length is within 2 bits of the information content
    for (let t = 0; t < 600; t++) {
        const k = 2 + R(20), counts = Array.from({ length: k }, () => 1 + R(R(3) ? 50 : 3000)), total = counts.reduce((a, b) => a + b, 0);
        const len = R(2000), msg = [];
        for (let i = 0; i < len; i++) { let u = R(total), s = 0; while (u >= counts[s]) u -= counts[s++]; msg.push(s); }
        const bits = C.acEncode(msg, C.staticModel(counts)), back = C.acDecode(bits, len, C.staticModel(counts));
        ok(back.join() === msg.join(), 'static round trip');
        if (total < 65536) { const info = C.informationBits(msg, counts); worstOver = Math.max(worstOver, bits.length - info); ok(bits.length <= info + 2 + len * 1e-6, 'static length ' + bits.length + ' ' + info); }
        n++;
    }
    // adaptive model with a Fenwick tree: round trip on random byte strings, including skewed and long ones
    for (let t = 0; t < 200; t++) {
        const len = R(5000), skew = R(4), msg = Array.from({ length: len }, () => skew ? (R(10) < 8 ? 97 : R(256)) : R(256));
        const bits = C.acEncode(msg, C.adaptiveModel(256)), back = C.acDecode(bits, len, C.adaptiveModel(256));
        ok(back.join() === msg.join(), 'adaptive round trip');
    }
    // the Fenwick model's cumulative ranges and search agree with a plain table
    const m = C.adaptiveModel(300);
    for (let i = 0; i < 20000; i++) m.update(R(R(2) ? 5 : 300));
    for (let s = 0; s < 300; s++) { const [a, b] = m.range(s); ok(b > a && m.find(a) === s && m.find(b - 1) === s, 'fenwick find ' + s); }
    // a skewed binary source beats Huffman's one bit per symbol: p = 0.95 has entropy 0.286
    const N = 100000, coin = Array.from({ length: N }, () => (R(100) < 95 ? 0 : 1)), ones = coin.reduce((a, b) => a + b, 0);
    const cbits = C.acEncode(coin, C.staticModel([N - ones, ones])).length, H = -(0.95 * Math.log2(0.95) + 0.05 * Math.log2(0.05));
    ok(cbits / N < H + 0.01 && C.acDecode(C.acEncode(coin, C.staticModel([N - ones, ones])), N, C.staticModel([N - ones, ones])).join() === coin.join(), 'coin ' + cbits / N);
    const abits = C.acEncode(coin, C.adaptiveModel(2)).length;
    ok(abits / N < H + 0.02, 'adaptive coin ' + abits / N);
    // text: UTF-8 round trip and compression of English
    const text = 'Arithmetic coding narrows an interval for every symbol, and the width that is left says how many bits the message needs. Ünïcödé ✓ and emoji 🎉 survive too. '.repeat(20);
    const bytes = C.utf8Bytes(text), tb = C.acEncode(bytes, C.adaptiveModel(256));
    ok(C.utf8String(C.acDecode(tb, bytes.length, C.adaptiveModel(256))) === text && C.utf8String(C.utf8Bytes('héllo 🎉')) === 'héllo 🎉', 'text round trip');
    return 'static coding round-tripped ' + n + ' random messages and was never more than ' + worstOver.toFixed(2) + ' bits over the information content; the adaptive Fenwick-tree model round-tripped 200 byte strings; a 0.95 coin took ' + (cbits / N).toFixed(4) + ' bits per toss with known counts and ' + (abits / N).toFixed(4) + ' adaptively, against an entropy of ' + H.toFixed(4) + ' and Huffman\'s 1; ' + bytes.length + ' bytes of repeated text took ' + (tb.length / bytes.length).toFixed(2) + ' bits per byte adaptively';
};
