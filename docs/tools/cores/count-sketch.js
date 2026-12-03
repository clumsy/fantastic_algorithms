// BEGIN core
// AMS "tug of war" and Count Sketch: add each item to a counter with a random
// sign. Other items cancel on average, so a counter times the item's sign
// estimates its count, and a squared counter estimates the sum of squared counts.
function hash32(str, seed) {
    let h = (2166136261 ^ seed) >>> 0;
    for (let i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 16777619); }
    h ^= h >>> 16; h = Math.imul(h, 0x85ebca6b); h ^= h >>> 13; h = Math.imul(h, 0xc2b2ae35); h ^= h >>> 16;
    return h >>> 0;
}

function median(xs) { const s = xs.slice().sort((a, b) => a - b), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; }

class CountSketch {
    constructor(depth, width, seed = 1) {
        this.depth = depth; this.width = width; this.seed = seed;
        this.rows = Array.from({ length: depth }, () => new Float64Array(width));
    }
    cell(i, item) {                             // bucket and sign of item in row i
        const h = hash32(String(item), this.seed * 1000 + i);
        return [h % this.width, (h >>> 31) ? 1 : -1];   // top bit for the sign, the rest picks the bucket
    }
    add(item, count = 1) {
        for (let i = 0; i < this.depth; i++) { const [b, s] = this.cell(i, item); this.rows[i][b] += s * count; }
    }
    estimate(item) {                            // median over rows of sign * counter: unbiased in each row
        const v = [];
        for (let i = 0; i < this.depth; i++) { const [b, s] = this.cell(i, item); v.push(s * this.rows[i][b]); }
        return median(v);
    }
    // sum of squared counts (F2): each row's sum of squared counters is an unbiased estimate
    secondMoment() { return median(this.rows.map(r => r.reduce((t, c) => t + c * c, 0))); }
}
// END core
