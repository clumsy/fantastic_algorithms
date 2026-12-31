'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's four bits, the mistake at place 5, and the table of costs
    const word = C.hammingEncode([1, 0, 1, 1], 3), bad5 = word.slice(); bad5[4] ^= 1; ok(word.join('') === '0110011' && (3 ^ 6 ^ 7) === 2 && C.syndrome(bad5) === 5, 'four bits');
    ok([3, 4, 7, 10].map(r => C.hammingParams(r)).map(h => h.k + ' ' + h.n).join() === '4 7,11 15,120 127,1013 1023', 'costs');
    let single = 0, doubles = 0;
    for (const r of [2, 3, 4, 5, 6]) {
        const { n, k } = C.hammingParams(r);
        for (let t = 0; t < 200; t++) {
            const data = Array.from({ length: k }, () => R(2)), c = C.hammingEncode(data, r);
            ok(C.syndrome(c) === 0 && C.hammingDecode(c).data.join() === data.join(), 'codeword');
            for (let pos = 1; pos <= n; pos++) {                       // every single error is corrected, and the syndrome names it
                const bad = c.slice(); bad[pos - 1] ^= 1;
                const d = C.hammingDecode(bad); ok(d.syndrome === pos && d.data.join() === data.join(), 'single ' + r + ' ' + pos); single++;
            }
            // SECDED: singles corrected, every double detected
            const e = C.secdedEncode(data, r);
            for (let a = 0; a < e.length; a++) {
                const one = e.slice(); one[a] ^= 1; const d1 = C.secdedDecode(one);
                ok(d1.status === 'corrected' && d1.data.join() === data.join(), 'secded single');
                if (t < 20) for (let b = a + 1; b < e.length; b++) { const two = one.slice(); two[b] ^= 1; ok(C.secdedDecode(two).status === 'double error detected', 'secded double'); doubles++; }
            }
        }
    }
    // minimum distances: 3 for Hamming(7,4), 4 with the extra parity bit; Hamming codes are perfect
    const H7 = C.allCodewords(d => C.hammingEncode(d, 3), 4), E8 = C.allCodewords(d => C.secdedEncode(d, 3), 4), H15 = C.allCodewords(d => C.hammingEncode(d, 4), 11);
    ok(C.minimumDistance(H7) === 3 && C.minimumDistance(E8) === 4 && C.minimumDistance(H15) === 3, 'distances');
    for (const r of [2, 3, 4, 5, 6, 7]) { const { n, k } = C.hammingParams(r); ok(C.spherePackingMax(n, 1) === 2 ** k, 'perfect ' + r); }
    // against a 3-fold repetition code at bit error rate 1%: Hamming(7,4) sends 4 bits in 7, repetition 1 in 3
    const p = 0.01, h = C.blockFailure(7, 1, p), rep = 1 - (1 - C.blockFailure(3, 1, p)) ** 4;
    ok(h < 0.0021 && rep < h, 'failure ' + h + ' ' + rep);
    return 'every single-bit error was corrected, with the syndrome naming its position, for Hamming codes of 3 to 63 bits on 1,000 random words (' + single.toLocaleString('en-US') + ' cases); SECDED corrected every single error and detected all ' + doubles.toLocaleString('en-US') + ' double errors tried; minimum distance 3 for Hamming(7,4) and (15,11), 4 for the extended (8,4); Hamming codes meet the sphere-packing bound exactly up to 127 bits; at a 1% bit error rate a Hamming(7,4) block fails with probability ' + h.toFixed(5) + ', four bits by 3-fold repetition ' + rep.toFixed(5) + ' at 12 bits instead of 7';
};
