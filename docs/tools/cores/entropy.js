// BEGIN core
// Entropy and information-theoretic lower bounds. A source that emits symbol i with probability p_i has entropy
// H = sum p_i log2(1 / p_i) bits per symbol: no lossless code can use fewer on average (Shannon's source coding
// theorem), and the Kraft inequality sum 2^(-len_i) <= 1 says which codeword lengths a prefix code can have.
// The same counting bounds algorithms: telling apart N possible answers with yes/no questions takes at least
// log2 N of them in the worst case, so comparison sorting needs log2(n!) ~ n log2 n - 1.44 n comparisons.
function entropy(p) { let h = 0; for (const x of p) if (x > 0) h -= x * Math.log2(x); return h; }
function normalise(w) { const s = w.reduce((a, b) => a + b, 0); return w.map(x => x / s); }
function entropyOfText(s) { const c = new Map(); for (const ch of s) c.set(ch, (c.get(ch) || 0) + 1); return { H: entropy(normalise([...c.values()])), counts: c }; }
const kraftSum = lens => lens.reduce((a, l) => a + Math.pow(2, -l), 0);
// a prefix code with given lengths exists iff the Kraft sum is at most 1: assign codewords in order of length
function codeFromLengths(lens) {
    if (kraftSum(lens) > 1 + 1e-12) return null;
    const order = lens.map((l, i) => [l, i]).sort((a, b) => a[0] - b[0] || a[1] - b[1]), out = new Array(lens.length);
    let code = 0, prev = 0;
    for (const [l, i] of order) { code <<= (l - prev); prev = l; out[i] = l ? code.toString(2).padStart(l, '0') : ''; code++; }
    return out;
}
const isPrefixFree = words => words.every((a, i) => words.every((b, j) => i === j || !b.startsWith(a)));
// Shannon's code: length ceil(log2 1/p) per symbol, always within one bit of the entropy
const shannonLengths = p => p.map(x => Math.ceil(-Math.log2(x) - 1e-12));
function huffmanLengths(p) {                     // optimal prefix code lengths, for comparison
    if (p.length === 1) return [1];
    let nodes = p.map((w, i) => ({ w, leaves: [i] })); const len = new Array(p.length).fill(0);
    while (nodes.length > 1) {
        nodes.sort((a, b) => a.w - b.w);
        const [a, b] = nodes.splice(0, 2);
        for (const i of [...a.leaves, ...b.leaves]) len[i]++;
        nodes.push({ w: a.w + b.w, leaves: [...a.leaves, ...b.leaves] });
    }
    return len;
}
const averageLength = (p, lens) => p.reduce((a, x, i) => a + x * lens[i], 0);
// coding blocks of k symbols at once: the per-symbol cost of Huffman on the k-th power of the source falls to H
function blockHuffman(p, k) {
    let probs = [1];
    for (let t = 0; t < k; t++) probs = probs.flatMap(q => p.map(x => q * x));
    return averageLength(probs, huffmanLengths(probs)) / k;
}
// the counting bound for sorting, and merge sort's worst case for comparison
function log2Factorial(n) { let s = 0; for (let i = 2; i <= n; i++) s += Math.log2(i); return s; }
function mergeSortWorst(n) { let s = 0; for (let k = 1; k <= n; k++) s += Math.ceil(Math.log2(k)); return s; }   // n ceil(lg n) - 2^ceil(lg n) + 1
// the number of bits to name one of N things, and of a k-subset of n things
const bitsToChoose = (n, k) => (log2Factorial(n) - log2Factorial(k) - log2Factorial(n - k));
// Cross-entropy and KL divergence: coding a source p with a code built for q costs
//     H(p, q) = sum p_i log2(1 / q_i) = H(p) + D(p || q)
// bits per symbol, where D(p || q) = sum p_i log2(p_i / q_i) >= 0 (Gibbs' inequality) is the waste. A symbol with
// p_i > 0 and q_i = 0 makes both infinite: the code has no word for it.
function crossEntropy(p, q) { let h = 0; for (let i = 0; i < p.length; i++) if (p[i] > 0) h += q[i] > 0 ? -p[i] * Math.log2(q[i]) : Infinity; return h; }
function klDivergence(p, q) { let d = 0; for (let i = 0; i < p.length; i++) if (p[i] > 0) d += q[i] > 0 ? p[i] * Math.log2(p[i] / q[i]) : Infinity; return d; }
// counts of the symbols of text a and text b over their joint alphabet; add-one (Laplace) smoothing gives every
// symbol a nonzero estimate, which is what an adaptive coder does for symbols it has not seen yet
function jointCounts(a, b) {
    const syms = [...new Set([...a, ...b])].sort(), ca = new Map(), cb = new Map();
    for (const ch of a) ca.set(ch, (ca.get(ch) || 0) + 1);
    for (const ch of b) cb.set(ch, (cb.get(ch) || 0) + 1);
    return { syms, pa: syms.map(c => ca.get(c) || 0), pb: syms.map(c => cb.get(c) || 0) };
}
const smoothed = (counts, alpha = 1) => normalise(counts.map(c => c + alpha));
// code text b with Huffman lengths built from text a's (smoothed) frequencies, against b's own optimal code
function mismatch(a, b) {
    const { syms, pa, pb } = jointCounts(a, b), p = normalise(pb), q = smoothed(pa);
    const own = huffmanLengths(p), borrowed = huffmanLengths(q);
    return { syms, p, q, H: entropy(p), crossH: crossEntropy(p, q), kl: klDivergence(p, q),
             ownBits: averageLength(p, own), borrowedBits: averageLength(p, borrowed), shannonBorrowed: averageLength(p, shannonLengths(q)) };
}
// the negative log-likelihood of observed counts under a model q, in bits: N H(p_hat, q), the size of the data in
// q's code. It is smallest at q = p_hat, the maximum-likelihood estimate, where it equals N H(p_hat).
function negLogLikelihoodBits(counts, q) { let s = 0; counts.forEach((c, i) => { if (c > 0) s += q[i] > 0 ? -c * Math.log2(q[i]) : Infinity; }); return s; }
// KL between two coins, in nats: the exact exponent of the binomial tail, P(Bin(n, p) >= a n) = exp(-n D(a || p) + o(n))
function klBernoulliNats(a, p) {
    const t = (x, y) => x > 0 ? x * Math.log(x / y) : 0;
    return t(a, p) + t(1 - a, 1 - p);
}
function binomialTailLocal(n, p, k) {           // exact P(Bin(n, p) >= k) in log space, to compare with the KL exponent
    const lf = [0]; for (let i = 1; i <= n; i++) lf.push(lf[i - 1] + Math.log(i));
    let m = -Infinity; const terms = [];
    for (let j = Math.ceil(k - 1e-9); j <= n; j++) { const t = lf[n] - lf[j] - lf[n - j] + j * Math.log(p) + (n - j) * Math.log1p(-p); terms.push(t); if (t > m) m = t; }
    return Math.exp(m) * terms.reduce((s, t) => s + Math.exp(t - m), 0);
}
// minimal perfect hash functions: of the n^n functions from n keys to n slots, n! are bijections, so naming one
// takes at least log2(n^n / n!) bits, which tends to n log2 e = 1.4427 n
const mphfBitsPerKey = n => (n * Math.log2(n) - log2Factorial(n)) / n;
// END core
