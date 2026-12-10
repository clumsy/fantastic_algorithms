// BEGIN core
// Arithmetic coding with 32-bit integers (Witten, Neal and Cleary, 1987). The message is one number in [0, 1):
// each symbol narrows the current interval [low, high] to its share, proportional to its probability, so the
// final width is the product of the probabilities and naming a number inside it takes about log2(1 / product)
// bits, the information content. Instead of exact fractions the coder keeps 32-bit integer bounds and shifts
// out the leading bits as soon as low and high agree on them; when they straddle the middle without agreeing
// ("underflow"), it records a pending bit that is emitted, inverted, after the next settled one.
const ACHALF = 2 ** 31, ACQUARTER = 2 ** 30, ACTOP = 2 ** 32 - 1;
function makeEncoder() {
    let low = 0, high = ACTOP, pending = 0; const bits = [];
    const emit = b => { bits.push(b); for (; pending > 0; pending--) bits.push(1 - b); };
    return {
        bits,
        encode(cumLow, cumHigh, total) {           // the symbol owns [cumLow, cumHigh) out of total
            const range = high - low + 1;
            high = low + Math.floor(range * cumHigh / total) - 1;
            low = low + Math.floor(range * cumLow / total);
            for (;;) {
                if (high < ACHALF) emit(0);
                else if (low >= ACHALF) { emit(1); low -= ACHALF; high -= ACHALF; }
                else if (low >= ACQUARTER && high < 3 * ACQUARTER) { pending++; low -= ACQUARTER; high -= ACQUARTER; }
                else break;
                low = 2 * low; high = 2 * high + 1;
            }
        },
        finish() { pending++; emit(low < ACQUARTER ? 0 : 1); return bits; },
    };
}
function makeDecoder(bits) {
    let low = 0, high = ACTOP, value = 0, pos = 0;
    const next = () => (pos < bits.length ? bits[pos++] : 0);
    for (let i = 0; i < 32; i++) value = 2 * value + next();
    return {
        target(total) { const range = high - low + 1; return Math.floor(((value - low + 1) * total - 1) / range); },
        consume(cumLow, cumHigh, total) {
            const range = high - low + 1;
            high = low + Math.floor(range * cumHigh / total) - 1;
            low = low + Math.floor(range * cumLow / total);
            for (;;) {
                if (high < ACHALF) { /* nothing to subtract */ }
                else if (low >= ACHALF) { low -= ACHALF; high -= ACHALF; value -= ACHALF; }
                else if (low >= ACQUARTER && high < 3 * ACQUARTER) { low -= ACQUARTER; high -= ACQUARTER; value -= ACQUARTER; }
                else break;
                low = 2 * low; high = 2 * high + 1; value = 2 * value + next();
            }
        },
    };
}
// a static model: fixed counts, cumulative table, total kept below 2^16 so range * count stays exact in a double
function staticModel(counts) {
    let c = counts.slice(); let total = c.reduce((a, b) => a + b, 0);
    while (total >= 65536) { c = c.map(x => x ? Math.max(1, x >> 1) : 0); total = c.reduce((a, b) => a + b, 0); }
    const cum = [0]; for (const x of c) cum.push(cum[cum.length - 1] + x);
    return {
        total: () => total, range: s => [cum[s], cum[s + 1]],
        find(t) { let lo = 0, hi = c.length - 1; while (lo < hi) { const m = (lo + hi + 1) >> 1; if (cum[m] <= t) lo = m; else hi = m - 1; } return lo; },
        update() {},
    };
}
// an adaptive model: every symbol starts with count 1 and gains INC each time it is seen, so the coder learns the
// statistics as it goes and the decoder, seeing the same symbols, learns the same ones. Counts live in a Fenwick
// tree, which gives the cumulative counts and finds a symbol from a target in O(log n). Halving all counts when the
// total gets large keeps the arithmetic exact and lets old statistics fade.
function adaptiveModel(n, inc = 32) {
    const t = new Array(n + 1).fill(0), cnt = new Array(n).fill(0); let total = 0, LOG = 1;
    while ((1 << LOG) <= n) LOG++;
    const add = (i, d) => { cnt[i] += d; total += d; for (i++; i <= n; i += i & -i) t[i] += d; };
    const prefix = i => { let s = 0; for (; i > 0; i -= i & -i) s += t[i]; return s; };   // counts of symbols < i
    for (let i = 0; i < n; i++) add(i, 1);
    return {
        total: () => total, range: s => { const lo = prefix(s); return [lo, lo + cnt[s]]; },
        find(target) {                            // the symbol whose range holds target: descend the tree
            let pos = 0, rem = target;
            for (let k = 1 << LOG; k > 0; k >>= 1) if (pos + k <= n && t[pos + k] <= rem) { pos += k; rem -= t[pos]; }
            return pos;
        },
        update(s) {
            add(s, inc);
            if (total >= 65536 - inc) for (let i = 0; i < n; i++) { const half = Math.max(1, cnt[i] >> 1); if (half !== cnt[i]) add(i, half - cnt[i]); }
        },
    };
}
function acEncode(symbols, model) {
    const enc = makeEncoder();
    for (const s of symbols) { const [a, b] = model.range(s); enc.encode(a, b, model.total()); model.update(s); }
    return enc.finish();
}
function acDecode(bits, n, model) {
    const dec = makeDecoder(bits), out = [];
    for (let k = 0; k < n; k++) {
        const total = model.total(), s = model.find(dec.target(total)), [a, b] = model.range(s);
        dec.consume(a, b, total); model.update(s); out.push(s);
    }
    return out;
}
// the information content of a message under a static model, the length the coder approaches
function informationBits(symbols, counts) {
    const total = counts.reduce((a, b) => a + b, 0); let s = 0;
    for (const x of symbols) s += Math.log2(total / counts[x]);
    return s;
}
// exact interval narrowing in floating point, only to draw the nested intervals of a short message
function intervals(symbols, probs) {
    let low = 0, width = 1; const steps = [];
    const cum = [0]; for (const p of probs) cum.push(cum[cum.length - 1] + p);
    for (const s of symbols) { low += width * cum[s]; width *= probs[s]; steps.push({ s, low, width }); }
    return steps;
}
function utf8Bytes(str) {                         // UTF-8 encoding without TextEncoder, so the core runs anywhere
    const out = [];
    for (const ch of str) {
        let c = ch.codePointAt(0);
        if (c < 0x80) out.push(c);
        else if (c < 0x800) out.push(0xc0 | c >> 6, 0x80 | c & 63);
        else if (c < 0x10000) out.push(0xe0 | c >> 12, 0x80 | c >> 6 & 63, 0x80 | c & 63);
        else out.push(0xf0 | c >> 18, 0x80 | c >> 12 & 63, 0x80 | c >> 6 & 63, 0x80 | c & 63);
    }
    return out;
}
function utf8String(bytes) {
    let s = '', i = 0;
    while (i < bytes.length) {
        const b = bytes[i];
        const n = b < 0x80 ? 1 : b < 0xe0 ? 2 : b < 0xf0 ? 3 : 4;
        let c = n === 1 ? b : b & (0xff >> (n + 1));
        for (let k = 1; k < n; k++) c = c << 6 | bytes[i + k] & 63;
        s += String.fromCodePoint(c); i += n;
    }
    return s;
}
// END core
