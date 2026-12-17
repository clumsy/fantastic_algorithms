// BEGIN core
// A monotonic queue: the maximum of a sliding window in O(1) amortised per step. Keep
// the indices of the window whose values decrease from front to back. A new value
// removes every smaller value from the back (they can never be the maximum again: the
// new one is larger and leaves the window later), and the front leaves when it falls
// out of the window. The front is always the maximum.
class MonoQueue {
    constructor() { this.q = []; this.head = 0; }  // q[head..] are the live indices
    push(i, val, v) { while (this.q.length > this.head && val[this.q[this.q.length - 1]] <= v) this.q.pop(); this.q.push(i); }
    expire(before) {
        while (this.q.length > this.head && this.q[this.head] < before) this.head++;
        if (this.head > 64 && 2 * this.head > this.q.length) { this.q = this.q.slice(this.head); this.head = 0; }   // keep O(k) memory
    }
    front() { return this.q[this.head]; }
    size() { return this.q.length - this.head; }
}

// A queue that answers "the op of everything in it" for any associative op (min, gcd, matrix product...), where
// a monotonic queue only works for min and max. Two stacks: new items go on the back stack, each storing the op of
// itself and everything below it; the front stack stores the op of itself and everything above it towards the
// back. When the front stack runs out, the back stack is moved over in one go, so each item moves once.
class TwoStackQueue {
    constructor(op) { this.op = op; this.front = []; this.back = []; }   // entries are [value, aggregate]
    push(v) { const b = this.back; b.push([v, b.length ? this.op(b[b.length - 1][1], v) : v]); }
    pop() {
        if (!this.front.length) while (this.back.length) {
            const v = this.back.pop()[0], f = this.front;
            f.push([v, f.length ? this.op(v, f[f.length - 1][1]) : v]);
        }
        return this.front.pop()[0];
    }
    size() { return this.front.length + this.back.length; }
    query() {                                      // op over the queue, oldest first
        const f = this.front, b = this.back;
        if (!f.length) return b[b.length - 1][1];
        if (!b.length) return f[f.length - 1][1];
        return this.op(f[f.length - 1][1], b[b.length - 1][1]);
    }
}
function windowOp(a, k, op) {                      // op over every window a[i - k + 1 .. i]
    const Q = new TwoStackQueue(op), out = [];
    for (let i = 0; i < a.length; i++) { Q.push(a[i]); if (Q.size() > k) Q.pop(); if (i >= k - 1) out.push(Q.query()); }
    return out;
}

function windowMax(a, k, onStep = null) {         // the maximum of every window a[i - k + 1 .. i]
    const Q = new MonoQueue(), out = [];
    for (let i = 0; i < a.length; i++) {
        Q.push(i, a, a[i]);
        Q.expire(i - k + 1);
        if (i >= k - 1) out.push(a[Q.front()]);
        if (onStep) onStep({ i, live: Q.q.slice(Q.head), max: a[Q.front()] });
    }
    return out;
}

// A DP that uses it: pick a subsequence of a whose consecutive chosen indices are at
// most k apart, maximising its sum (at least one element).
//   dp[i] = a[i] + max(0, max of dp[j] for i - k <= j < i)
function maxGappedSumNaive(a, k) {                // O(nk)
    const dp = [];
    for (let i = 0; i < a.length; i++) { let best = 0; for (let j = Math.max(0, i - k); j < i; j++) best = Math.max(best, dp[j]); dp.push(a[i] + best); }
    return Math.max(...dp);
}
function maxGappedSum(a, k) {                     // O(n)
    const dp = [], Q = new MonoQueue();
    for (let i = 0; i < a.length; i++) {
        Q.expire(i - k);
        dp.push(a[i] + (Q.size() ? Math.max(0, dp[Q.front()]) : 0));
        Q.push(i, dp, dp[i]);
    }
    return Math.max(...dp);
}
// END core
