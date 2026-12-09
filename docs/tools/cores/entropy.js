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
// END core
