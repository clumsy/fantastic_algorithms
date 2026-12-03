// BEGIN core
// Karatsuba multiplication: split each number in halves, x = a B + b and
// y = c B + d, and use three half-size products instead of four:
//   x y = ac B^2 + ((a + b)(c + d) - ac - bd) B + bd.
// O(n^1.585) digit operations instead of O(n^2). Numbers are little-endian digit
// arrays in base 10 so the steps can be shown; BigInt checks the results.
const KBASE = 10;

function trim(a) { let n = a.length; while (n > 1 && a[n - 1] === 0) n--; return a.slice(0, n); }
function add(a, b) {
    const out = []; let carry = 0;
    for (let i = 0; i < Math.max(a.length, b.length) || carry; i++) { const s = (a[i] || 0) + (b[i] || 0) + carry; out.push(s % KBASE); carry = Math.floor(s / KBASE); }
    return out.length ? out : [0];
}
function sub(a, b) {                              // a - b, with a >= b
    const out = []; let borrow = 0;
    for (let i = 0; i < a.length; i++) { let s = a[i] - (b[i] || 0) - borrow; borrow = s < 0 ? 1 : 0; out.push(s + borrow * KBASE); }
    return trim(out);
}
function shift(a, k) { return a.length === 1 && a[0] === 0 ? [0] : new Array(k).fill(0).concat(a); }

function schoolbook(a, b, stats = null) {
    const out = new Array(a.length + b.length).fill(0);
    for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) { out[i + j] += a[i] * b[j]; if (stats) stats.mults++; }
    for (let i = 0, carry = 0; i < out.length; i++) { const s = out[i] + carry; out[i] = s % KBASE; carry = Math.floor(s / KBASE); }
    return trim(out);
}

function karatsuba(a, b, stats = null, cutoff = 32) {
    const n = Math.max(a.length, b.length);
    if (n <= cutoff) return schoolbook(a, b, stats);
    const h = n >> 1;
    const lo = x => trim(x.slice(0, h).length ? x.slice(0, h) : [0]), hi = x => trim(x.length > h ? x.slice(h) : [0]);
    const b0 = lo(a), a1 = hi(a), d0 = lo(b), c1 = hi(b);
    const ac = karatsuba(a1, c1, stats, cutoff), bd = karatsuba(b0, d0, stats, cutoff);
    const mid = sub(sub(karatsuba(add(a1, b0), add(c1, d0), stats, cutoff), ac), bd);
    return trim(add(add(shift(ac, 2 * h), shift(mid, h)), bd));
}

const toDigits = s => trim(s.replace(/^0+(?=\d)/, '').split('').reverse().map(Number));
const fromDigits = a => trim(a).slice().reverse().join('');
// END core
