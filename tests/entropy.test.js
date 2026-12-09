'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let n = 0;
    for (let t = 0; t < 500; t++) {
        const k = 2 + R(11), p = C.normalise(Array.from({ length: k }, () => 1 + R(100))), H = C.entropy(p);
        ok(H >= -1e-12 && H <= Math.log2(k) + 1e-12, 'entropy range');
        const hl = C.huffmanLengths(p), sl = C.shannonLengths(p), Lh = C.averageLength(p, hl), Ls = C.averageLength(p, sl);
        ok(Math.abs(C.kraftSum(hl) - 1) < 1e-9, "Huffman is a complete code");
        ok(C.kraftSum(sl) <= 1 + 1e-12, 'Shannon lengths satisfy Kraft');
        ok(H <= Lh + 1e-9 && Lh <= Ls + 1e-9 && Ls < H + 1 + 1e-9, 'H <= Huffman <= Shannon < H + 1');
        const words = C.codeFromLengths(sl); ok(words && C.isPrefixFree(words) && words.every((w, i) => w.length === sl[i]), 'code from lengths');
        n++;
    }
    // lengths that break Kraft cannot be a prefix code
    ok(C.codeFromLengths([1, 1, 2]) === null && C.kraftSum([1, 1, 2]) === 1.25, 'Kraft violated');
    // a uniform source of 2^k symbols has entropy k; a fair coin 1, a 0.9 coin 0.469
    ok(Math.abs(C.entropy([0.5, 0.5]) - 1) < 1e-12 && Math.abs(C.entropy([0.9, 0.1]) - 0.4690) < 1e-4, 'coins');
    // blocks approach the entropy for a skewed coin
    const b1 = C.blockHuffman([0.9, 0.1], 1), b4 = C.blockHuffman([0.9, 0.1], 4), b8 = C.blockHuffman([0.9, 0.1], 8);
    ok(b1 === 1 && b4 < 0.5 && b8 < b4 && b8 - 0.469 < 0.03, 'blocks ' + b1 + ' ' + b4 + ' ' + b8);
    // sorting: merge sort's worst case is within about 5% of log2 n! for n = 1,000
    for (const m of [10, 100, 1000]) ok(C.mergeSortWorst(m) >= Math.ceil(C.log2Factorial(m)), 'merge sort above the bound');
    const lb = C.log2Factorial(1000), ms = C.mergeSortWorst(1000);
    ok(ms / lb < 1.06, 'merge sort ' + ms + ' ' + lb);
    // English text
    const text = 'the quick brown fox jumps over the lazy dog and then the dog sleeps while the fox runs away into the woods';
    const e = C.entropyOfText(text);
    return 'for 500 random sources, H <= Huffman <= Shannon < H + 1 and both codes satisfy Kraft; a 0.9 coin has entropy 0.469 bits, Huffman on blocks of 1, 4 and 8 tosses used ' + b1.toFixed(3) + ', ' + b4.toFixed(3) + ' and ' + b8.toFixed(3) + ' bits per toss; sorting 1,000 items needs at least ' + Math.ceil(lb) + ' comparisons and merge sort uses at most ' + ms + '; a sample sentence has ' + e.H.toFixed(2) + ' bits per character over ' + e.counts.size + ' symbols';
};
