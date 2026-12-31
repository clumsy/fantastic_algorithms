'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's animals, the number that is 7 half of the time, the two coins, and four tosses together
    const zoo = [1 / 2, 1 / 4, 1 / 8, 1 / 8], four = [1 / 4, 1 / 4, 1 / 4, 1 / 4];
    ok(C.entropy(zoo) === 1.75 && C.crossEntropy(zoo, four) === 2 && C.klDivergence(zoo, four) === 0.25 && C.kraftSum([1, 2, 3, 3]) === 1, 'the animals');
    ok(Math.abs(C.entropy([0.5, ...new Array(999).fill(0.5 / 999)]) - 6) < 0.03, 'half of the time 7');
    ok(C.klDivergence([0.5, 0.5], [0.9, 0.1]).toFixed(2) === '0.74' && C.klDivergence([0.9, 0.1], [0.5, 0.5]).toFixed(2) === '0.53' && C.entropy([0.9, 0.1]).toFixed(2) === '0.47', 'the coins');
    ok(Math.ceil(C.log2Factorial(1000)) === 8530 && C.mergeSortWorst(1000) === 8977, 'sorting');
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
    // cross-entropy = entropy + KL, KL >= 0 with equality only at q = p, and it is not symmetric
    let asym = 0;
    for (let t = 0; t < 1000; t++) {
        const k = 2 + R(10), p = C.normalise(Array.from({ length: k }, () => R(50))), q = C.normalise(Array.from({ length: k }, () => 1 + R(50)));
        if (p.every(x => x === 0)) continue;
        const ce = C.crossEntropy(p, q), d = C.klDivergence(p, q);
        ok(Math.abs(ce - (C.entropy(p) + d)) < 1e-9 && d >= -1e-12, 'H(p, q) = H(p) + D(p || q) >= H(p)');
        ok(Math.abs(C.klDivergence(p, p)) < 1e-12, 'D(p || p) = 0');
        // Shannon lengths built for q, used on p, cost between H(p, q) and H(p, q) + 1; no prefix code beats H(p)
        const L = C.averageLength(p, C.shannonLengths(q));
        ok(L >= ce - 1e-9 && L < ce + 1 + 1e-9 && C.averageLength(p, C.huffmanLengths(q)) >= C.entropy(p) - 1e-9, 'mismatched code cost');
        if (p.every(x => x > 0) && Math.abs(C.klDivergence(q, p) - d) > 1e-3) asym++;
    }
    ok(asym > 500, 'asymmetric ' + asym);
    // maximum likelihood: -log2 of the likelihood is N times the cross-entropy, and the observed frequencies minimise it
    let mle = 0;
    for (let t = 0; t < 300; t++) {
        const k = 2 + R(6), counts = Array.from({ length: k }, () => R(30)), N = counts.reduce((x, y) => x + y, 0);
        if (!N) continue;
        const ph = counts.map(c => c / N), q = C.normalise(Array.from({ length: k }, () => 1 + R(40)));
        ok(Math.abs(C.negLogLikelihoodBits(counts, q) - N * C.crossEntropy(ph, q)) < 1e-6, 'NLL = N H(p_hat, q)');
        ok(C.negLogLikelihoodBits(counts, ph) <= C.negLogLikelihoodBits(counts, q) + 1e-9 && Math.abs(C.negLogLikelihoodBits(counts, ph) - N * C.entropy(ph)) < 1e-6, 'MLE is the observed frequencies');
        mle++;
    }
    // the ledger: p = 1/2, 1/4, 1/8, 1/8 against a 2-bit code; per-symbol extras +1, 0, -1, -1 average +0.25
    const lp = [0.5, 0.25, 0.125, 0.125], lq = [0.25, 0.25, 0.25, 0.25];
    ok(C.entropy(lp) === 1.75 && C.crossEntropy(lp, lq) === 2 && C.klDivergence(lp, lq) === 0.25, 'ledger');
    ok(lp.map((x, i) => Math.log2(x / lq[i])).join() === '1,0,-1,-1', 'some symbols get cheaper');
    // the coin both ways: 0.737 and 0.531 bits extra
    ok(Math.abs(C.klDivergence([0.5, 0.5], [0.9, 0.1]) - 0.737) < 1e-3 && Math.abs(C.klDivergence([0.9, 0.1], [0.5, 0.5]) - 0.531) < 1e-3, 'coin both ways');
    ok(C.klDivergence([0.5, 0.5], [1, 0]) === Infinity && C.crossEntropy([0.5, 0.5], [1, 0]) === Infinity, 'zero probability for a real symbol');
    // coding one text with another's frequencies
    const mm = C.mismatch('the quick brown fox jumps over the lazy dog', 'pack my box with five dozen liquor jugs');
    ok(mm.borrowedBits >= mm.ownBits - 1e-9 && Math.abs(mm.crossH - mm.H - mm.kl) < 1e-9 && isFinite(mm.crossH), 'mismatch ' + JSON.stringify([mm.ownBits, mm.borrowedBits]));
    // KL is the exact exponent of a binomial tail: -(1/n) ln P(Bin(n, 0.1) >= 0.2 n) tends to D(0.2 || 0.1) = 0.0444 nats
    const Dn = C.klBernoulliNats(0.2, 0.1), rates = [100, 1000, 10000].map(n => -Math.log(C.binomialTailLocal(n, 0.1, 0.2 * n)) / n);
    ok(Math.abs(Dn - 0.04440) < 1e-4 && rates.every(r => r > Dn) && Math.abs(rates[2] - Dn) < 0.001, 'Chernoff exponent ' + rates + ' ' + Dn);
    for (const n of [100, 1000]) ok(C.binomialTailLocal(n, 0.1, 0.2 * n) <= Math.exp(-n * Dn) + 1e-300, 'Chernoff-KL bound holds');
    // the minimal perfect hashing bound tends to log2 e bits per key
    ok(Math.abs(C.mphfBitsPerKey(1e6) - Math.LOG2E) < 1e-4 && C.mphfBitsPerKey(100) < Math.LOG2E, 'log2 e ' + C.mphfBitsPerKey(1e6));
    // English text
    const text = 'the quick brown fox jumps over the lazy dog and then the dog sleeps while the fox runs away into the woods';
    const e = C.entropyOfText(text);
    return 'H(p, q) = H(p) + D(p || q) with D >= 0 on 1,000 random pairs; on ' + mle + ' random samples, -log2 of the likelihood equalled N H(p_hat, q) and was smallest at the observed frequencies; a code built for q costs between H(p, q) and H(p, q) + 1 bits on p; -(1/n) ln of the binomial tail at twice the mean of Bin(n, 0.1) fell to ' + rates[2].toFixed(4) + ' at n = 10,000, against D(0.2 || 0.1) = ' + Dn.toFixed(4) + ' nats; for 500 random sources, H <= Huffman <= Shannon < H + 1 and both codes satisfy Kraft; a 0.9 coin has entropy 0.469 bits, Huffman on blocks of 1, 4 and 8 tosses used ' + b1.toFixed(3) + ', ' + b4.toFixed(3) + ' and ' + b8.toFixed(3) + ' bits per toss; sorting 1,000 items needs at least ' + Math.ceil(lb) + ' comparisons and merge sort uses at most ' + ms + '; a sample sentence has ' + e.H.toFixed(2) + ' bits per character over ' + e.counts.size + ' symbols';
};
