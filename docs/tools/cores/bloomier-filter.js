// BEGIN core
// Bloomier filter as a static function: store a value for each key of a fixed
// set in about 1.23 cells per key, by the same 3-hypergraph peeling as an xor
// filter. An extra check byte makes keys outside the set return null with
// probability 255/256.
function hash32(str, seed) {
    let h = (2166136261 ^ seed) >>> 0;
    for (let i = 0; i < str.length; i++) { h ^= str.charCodeAt(i); h = Math.imul(h, 16777619); }
    h ^= h >>> 16; h = Math.imul(h, 0x85ebca6b); h ^= h >>> 13; h = Math.imul(h, 0xc2b2ae35); h ^= h >>> 16;
    return h >>> 0;
}

class Bloomier {
    // map: Map from key string to an integer value in [0, 2^24)
    static build(map, maxTries = 64) {
        const keys = [...map.keys()], block = Math.floor((1.23 * keys.length + 32) / 3) + 1;
        for (let seed = 1; seed <= maxTries; seed++) {
            const f = new Bloomier(block, seed);
            if (f.fill(keys, map)) return f;
        }
        throw new Error('construction failed');
    }
    constructor(block, seed) { this.block = block; this.seed = seed; this.cells = new Uint32Array(3 * block); }

    slots(k) {
        const b = this.block;
        return [hash32(k, this.seed) % b, b + hash32(k, this.seed + 1000) % b, 2 * b + hash32(k, this.seed + 2000) % b];
    }
    // 8-bit check plus 24-bit value, packed into one 32-bit cell
    mask(k) { return (hash32(k, this.seed + 3000) & 0xff) << 24; }

    fill(keys, map) {
        const m = this.cells.length, count = new Int32Array(m), xorIdx = new Int32Array(m), slotOf = keys.map(k => this.slots(k));
        slotOf.forEach((ss, i) => ss.forEach(s => { count[s]++; xorIdx[s] ^= i; }));
        const queue = [], order = [];
        for (let s = 0; s < m; s++) if (count[s] === 1) queue.push(s);
        while (queue.length) {
            const s = queue.pop();
            if (count[s] !== 1) continue;
            const i = xorIdx[s];
            order.push([i, s]);
            for (const t of slotOf[i]) { count[t]--; xorIdx[t] ^= i; if (count[t] === 1) queue.push(t); }
        }
        if (order.length !== keys.length) return false;
        for (let j = order.length - 1; j >= 0; j--) {
            const [i, s] = order[j], [a, b, c] = slotOf[i];
            this.cells[s] = 0;
            this.cells[s] = (this.mask(keys[i]) | map.get(keys[i])) ^ this.cells[a] ^ this.cells[b] ^ this.cells[c];
        }
        return true;
    }

    get(k) {
        const [a, b, c] = this.slots(k), x = (this.cells[a] ^ this.cells[b] ^ this.cells[c]) >>> 0;
        return (x & 0xff000000) >>> 0 === this.mask(k) >>> 0 ? x & 0xffffff : null;
    }
}
// END core
