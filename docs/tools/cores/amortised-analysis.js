// BEGIN core
// Amortised analysis by example: structures whose single operations are sometimes expensive but whose total cost
// over any sequence is small. Each one counts its real cost in elementary steps so the bounds can be checked.
//
// A dynamic array that doubles when full and halves when a quarter full. A push costs 1, plus the number of items
// copied when it grows; a pop costs 1, plus the copies when it shrinks. Potential: phi = |2 size - capacity|,
// roughly; the tests check the bound total <= 3 * operations directly.
class DynArray {
    constructor(shrinkAt = 4) { this.cap = 1; this.size = 0; this.data = new Array(1); this.shrinkAt = shrinkAt; this.cost = 0; this.last = 0; }
    resize(c) { const d = new Array(c); for (let i = 0; i < this.size; i++) d[i] = this.data[i]; this.last += this.size; this.data = d; this.cap = c; }
    push(x) {
        this.last = 1;
        if (this.size === this.cap) this.resize(2 * this.cap);
        this.data[this.size++] = x; this.cost += this.last; return this.last;
    }
    pop() {
        this.last = 1;
        const x = this.data[--this.size];
        if (this.cap > 1 && this.size <= this.cap / this.shrinkAt) this.resize(this.cap >> 1);
        this.cost += this.last; return x;
    }
}
// A binary counter: an increment flips the trailing ones to zero and one zero to one. Accounting: charge 2 per
// increment, 1 to set a bit and 1 saved on that bit to pay for clearing it later, so the flips never exceed 2n.
class BinaryCounter {
    constructor(bits = 32) { this.b = new Uint8Array(bits); this.flips = 0; }
    increment() { let i = 0, f = 0; while (i < this.b.length && this.b[i]) { this.b[i++] = 0; f++; } if (i < this.b.length) { this.b[i] = 1; f++; } this.flips += f; return f; }
    ones() { return this.b.reduce((a, x) => a + x, 0); }
    value() { return this.b.reduceRight((a, x) => a * 2 + x, 0); }
}
// A stack with multipop(k): one call can pop everything, but each item is popped at most once after its push, so
// n operations of any mix cost at most 2n. The aggregate method.
class MultipopStack {
    constructor() { this.s = []; this.cost = 0; }
    push(x) { this.s.push(x); this.cost++; return 1; }
    multipop(k) { let c = 0; while (k-- > 0 && this.s.length) { this.s.pop(); c++; } this.cost += Math.max(c, 1); return Math.max(c, 1); }
}
// the potential of a dynamic array, as in CLRS: 2 size - cap when at least half full, cap / 2 - size below that
function arrayPotential(a) { return a.size >= a.cap / 2 ? 2 * a.size - a.cap : a.cap / 2 - a.size; }
// run a sequence of 'push' and 'pop' operations; returns each operation's real cost and the running average
function runArray(ops, shrinkAt) {
    const a = new DynArray(shrinkAt), costs = [], avg = [], phi = [];
    ops.forEach((op, i) => { if (op === 'push') a.push(i); else a.pop(); costs.push(a.last); avg.push(a.cost / (i + 1)); phi.push(arrayPotential(a)); });
    return { costs, avg, phi, total: a.cost, cap: a.cap };
}
// the sequence that defeats shrinking at half: fill to a power of two, then alternate push and pop across it
function thrashOps(n) {
    const ops = [];
    let m = 1; while (2 * m <= n / 2) m *= 2;
    for (let i = 0; i < m; i++) ops.push('push');
    while (ops.length < n) ops.push(ops.length % 2 ? 'pop' : 'push');
    return ops;
}
// END core
