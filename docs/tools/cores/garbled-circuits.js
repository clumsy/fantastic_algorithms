// BEGIN core
// Two parties compute a function of their inputs while each learns only the result (Yao's garbled circuits). The
// garbler gives every wire of a Boolean circuit two random labels, one meaning 0 and one meaning 1, and replaces
// each gate's truth table by four encrypted rows: the row for inputs (a, b) encrypts the output label under the two
// input labels. The evaluator, holding one label per input wire, can open exactly one row per gate. It gets the
// labels for its own inputs by oblivious transfer: the garbler offers both and cannot tell which one it took.
// SHA-256 serves as the key derivation; the OT is the Chou-Orlandi protocol in the RFC 3526 group.
// For learning only: not constant-time, honest-but-curious parties.
const SHA256_K = new Uint32Array([
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5, 0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da, 0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85, 0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3, 0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2]);
const SHA256_H0 = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19];
const rotr = (x, n) => (x >>> n) | (x << (32 - n));
function sha256Compress(H, block, trace) {        // H: 8 words, updated in place; block: 16 words
    const W = new Uint32Array(64);
    for (let t = 0; t < 16; t++) W[t] = block[t];
    for (let t = 16; t < 64; t++) {
        const s0 = rotr(W[t - 15], 7) ^ rotr(W[t - 15], 18) ^ (W[t - 15] >>> 3), s1 = rotr(W[t - 2], 17) ^ rotr(W[t - 2], 19) ^ (W[t - 2] >>> 10);
        W[t] = (W[t - 16] + s0 + W[t - 7] + s1) >>> 0;
    }
    let [a, b, c, d, e, f, g, h] = H;
    for (let t = 0; t < 64; t++) {
        const S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25), ch = (e & f) ^ (~e & g), t1 = (h + S1 + ch + SHA256_K[t] + W[t]) >>> 0;
        const S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22), maj = (a & b) ^ (a & c) ^ (b & c), t2 = (S0 + maj) >>> 0;
        h = g; g = f; f = e; e = (d + t1) >>> 0; d = c; c = b; b = a; a = (t1 + t2) >>> 0;
        if (trace) trace.push([a, b, c, d, e, f, g, h]);
    }
    const out = [a, b, c, d, e, f, g, h];
    for (let i = 0; i < 8; i++) H[i] = (H[i] + out[i]) >>> 0;
}
function sha256Pad(bytes) {                       // Uint8Array -> 16-word blocks
    const n = bytes.length, total = Math.ceil((n + 9) / 64) * 64, buf = new Uint8Array(total);
    buf.set(bytes); buf[n] = 0x80;
    const bits = n * 8;                           // the length in bits, big-endian, in the last 8 bytes
    for (let i = 0; i < 8; i++) buf[total - 1 - i] = Math.floor(bits / 2 ** (8 * i)) & 0xff;
    const blocks = [];
    for (let o = 0; o < total; o += 64) { const w = new Uint32Array(16); for (let t = 0; t < 16; t++) w[t] = (buf[o + 4 * t] << 24 | buf[o + 4 * t + 1] << 16 | buf[o + 4 * t + 2] << 8 | buf[o + 4 * t + 3]) >>> 0; blocks.push(w); }
    return blocks;
}
function sha256(bytes) {                          // Uint8Array -> Uint8Array(32)
    const H = SHA256_H0.slice();
    for (const blk of sha256Pad(bytes)) sha256Compress(H, blk);
    const out = new Uint8Array(32);
    H.forEach((w, i) => { out[4 * i] = w >>> 24; out[4 * i + 1] = w >>> 16 & 255; out[4 * i + 2] = w >>> 8 & 255; out[4 * i + 3] = w & 255; });
    return out;
}
const utf8 = s => new TextEncoder().encode(s);
const hex = b => [...b].map(x => x.toString(16).padStart(2, '0')).join('');
function modPow(b, e, m) { let r = 1n; b %= m; if (b < 0n) b += m; for (; e > 0n; e >>= 1n) { if (e & 1n) r = r * b % m; b = b * b % m; } return r; }
function secureBytes(n) { const a = new Uint8Array(n); globalThis.crypto.getRandomValues(a); return a; }
function randBelow(n, bytes = secureBytes) {     // uniform in [0, n) by rejection
    const len = (n.toString(2).length + 7) >> 3;
    for (;;) { let x = 0n; for (const v of bytes(len)) x = x << 8n | BigInt(v); x &= (1n << BigInt(n.toString(2).length)) - 1n; if (x < n) return x; }
}
const concatBytes = (...a) => { const out = new Uint8Array(a.reduce((s, x) => s + x.length, 0)); let o = 0; for (const x of a) { out.set(x, o); o += x.length; } return out; };
const MODP2048 = BigInt('0x' + 'FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD129024E088A67CC74020BBEA63B139B22514A08798E3404DD' +
    'EF9519B3CD3A431B302B0A6DF25F14374FE1356D6D51C245E485B576625E7EC6F44C42E9A637ED6B0BFF5CB6F406B7ED' +
    'EE386BFB5A899FA5AE9F24117C4B1FE649286651ECE45B3DC2007CB8A163BF0598DA48361C55D39A69163FA8FD24CF5F' +
    '83655D23DCA3AD961C62F356208552BB9ED529077096966D670C354E4ABC9804F1746C08CA18217C32905E462E36CE3B' +
    'E39E772C180E86039B2783A2EC07A28FB5C55DF06F4C52C9DE2BCBF6955817183995497CEA956AE515D2261898FA0510' +
    '15728E5A8AACAA68FFFFFFFFFFFFFFFF');
const OT = { p: MODP2048, q: (MODP2048 - 1n) / 2n, g: 4n };
const bigToBytes = (x, len = 256) => { const out = new Uint8Array(len); for (let i = len - 1; i >= 0; i--) { out[i] = Number(x & 255n); x >>= 8n; } return out; };
const xorBytes = (a, b) => a.map((v, i) => v ^ b[i]);
const LABEL = 16;                                  // bytes per wire label

// 1-out-of-2 oblivious transfer. Sender: A = g^a. Receiver with choice bit b: B = g^k, or A g^k for b = 1.
// Sender's keys: H(B^a) and H((B / A)^a); the receiver can compute only H(A^k), which is the one for its choice.
function otSenderSetup(G = OT, bytes = secureBytes) { const a = 1n + randBelow(G.q - 1n, bytes); return { a, A: modPow(G.g, a, G.p) }; }
function otReceiverChoose(G, A, bit, bytes = secureBytes) { const k = 1n + randBelow(G.q - 1n, bytes), gk = modPow(G.g, k, G.p); return { k, B: bit ? A * gk % G.p : gk }; }
function otSenderSend(G, a, A, B, m0, m1) {
    const k0 = sha256(bigToBytes(modPow(B, a, G.p))).slice(0, m0.length), k1 = sha256(bigToBytes(modPow(B * modPow(A, G.p - 2n, G.p) % G.p, a, G.p))).slice(0, m1.length);
    return [xorBytes(m0, k0), xorBytes(m1, k1)];
}
function otReceiverOpen(G, k, A, bit, e) { const key = sha256(bigToBytes(modPow(A, k, G.p))).slice(0, e[bit].length); return xorBytes(e[bit], key); }

// circuits: wires 0..n-1, inputs first; gates { a, b, out, table: [f(0,0), f(0,1), f(1,0), f(1,1)] }
const G2 = { AND: [0, 0, 0, 1], OR: [0, 1, 1, 1], XOR: [0, 1, 1, 0], NAND: [1, 1, 1, 0], XNOR: [1, 0, 0, 1], ANDNOT: [0, 0, 1, 0] };
function evalPlain(circuit, inputs) {
    const v = inputs.slice();
    for (const g of circuit.gates) v[g.out] = g.table[2 * v[g.a] + v[g.b]];
    return circuit.outputs.map(w => v[w]);
}
// a > b for two n-bit numbers, a from the garbler (wires 0..n-1) and b from the evaluator (n..2n-1), lowest bit first:
// going up from the lowest bit, gt = (a_i AND NOT b_i) OR (a_i XNOR b_i AND gt)
function greaterThan(n) {
    const gates = []; let w = 2 * n, gt = -1;
    for (let i = 0; i < n; i++) {
        const lt = w++; gates.push({ a: i, b: n + i, out: lt, table: G2.ANDNOT });
        if (gt < 0) { gt = lt; continue; }
        const eq = w++, keep = w++, nx = w++;
        gates.push({ a: i, b: n + i, out: eq, table: G2.XNOR }, { a: eq, b: gt, out: keep, table: G2.AND }, { a: lt, b: keep, out: nx, table: G2.OR });
        gt = nx;
    }
    return { wires: w, inputs: 2 * n, gates, outputs: [gt] };
}
// a + b for two n-bit numbers, a ripple-carry adder with n + 1 output bits
function adder(n) {
    const gates = []; let w = 2 * n, carry = -1; const outputs = [];
    for (let i = 0; i < n; i++) {
        const x = w++; gates.push({ a: i, b: n + i, out: x, table: G2.XOR });
        if (carry < 0) { const c = w++; gates.push({ a: i, b: n + i, out: c, table: G2.AND }); outputs.push(x); carry = c; continue; }
        const s = w++, c1 = w++, c2 = w++, c = w++;
        gates.push({ a: x, b: carry, out: s, table: G2.XOR }, { a: i, b: n + i, out: c1, table: G2.AND }, { a: x, b: carry, out: c2, table: G2.AND }, { a: c1, b: c2, out: c, table: G2.OR });
        outputs.push(s); carry = c;
    }
    outputs.push(carry);
    return { wires: w, inputs: 2 * n, gates, outputs };
}

// garbling. Each label's last bit is its "pointer": the two labels of a wire get opposite pointers, chosen at random,
// so the evaluator knows which of the four rows to open without learning what its labels mean (point and permute).
function garble(circuit, bytes = secureBytes) {
    const labels = [];
    for (let w = 0; w < circuit.wires; w++) {
        const l0 = bytes(LABEL), l1 = bytes(LABEL), p = l0[LABEL - 1] & 1;
        l1[LABEL - 1] = (l1[LABEL - 1] & 254) | (p ^ 1);
        labels.push([l0, l1]);
    }
    const ptr = l => l[LABEL - 1] & 1;
    const tables = circuit.gates.map((g, gi) => {
        const rows = new Array(4);
        for (const va of [0, 1]) for (const vb of [0, 1]) {
            const La = labels[g.a][va], Lb = labels[g.b][vb], key = sha256(concatBytes(La, Lb, Uint8Array.of(gi >> 8, gi & 255))).slice(0, LABEL);
            rows[2 * ptr(La) + ptr(Lb)] = xorBytes(labels[g.out][g.table[2 * va + vb]], key);
        }
        return rows;
    });
    // the output decoding: the pointer bit of each output's 0-label, so the evaluator can read the result
    const decode = circuit.outputs.map(w => ptr(labels[w][0]));
    return { labels, tables, decode };
}
function evalGarbled(circuit, tables, decode, inputLabels, stats = null) {
    const L = inputLabels.slice(), ptr = l => l[LABEL - 1] & 1;
    circuit.gates.forEach((g, gi) => {
        const La = L[g.a], Lb = L[g.b], key = sha256(concatBytes(La, Lb, Uint8Array.of(gi >> 8, gi & 255))).slice(0, LABEL);
        L[g.out] = xorBytes(tables[gi][2 * ptr(La) + ptr(Lb)], key);
        if (stats) stats.rows++;
    });
    return circuit.outputs.map((w, i) => ptr(L[w]) ^ decode[i]);
}

// the whole two-party run: the garbler's input a, the evaluator's input b, n bits each; returns what each side sends
function yao(circuit, aBits, bBits, bytes = secureBytes) {
    const n = aBits.length, gc = garble(circuit, bytes), inputLabels = [];
    aBits.forEach((v, i) => inputLabels[i] = gc.labels[i][v]);                               // sent in the clear: random-looking
    let otMessages = 0;
    bBits.forEach((v, i) => {                                                                // one OT per evaluator input bit
        const S = otSenderSetup(OT, bytes), Rc = otReceiverChoose(OT, S.A, v, bytes), e = otSenderSend(OT, S.a, S.A, Rc.B, gc.labels[n + i][0], gc.labels[n + i][1]);
        inputLabels[n + i] = otReceiverOpen(OT, Rc.k, S.A, v, e); otMessages += 3;
    });
    const stats = { rows: 0 }, out = evalGarbled(circuit, gc.tables, gc.decode, inputLabels, stats);
    return { out, rowsOpened: stats.rows, tableBytes: gc.tables.length * 4 * LABEL, otMessages, garbled: gc, inputLabels };
}
const toBits = (x, n) => Array.from({ length: n }, (_, i) => x >> i & 1);
const fromBits = b => b.reduce((s, v, i) => s + (v << i), 0);
// END core
