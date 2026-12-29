// BEGIN core
// Binary search, stated as the search for the boundary of a monotone predicate: given pred false on a prefix of
// [lo, hi) and true on the rest, find the first index where it is true. The invariant is that everything before
// lo is false and everything from hi on is true; each step halves [lo, hi) and keeps the invariant, so at most
// ceil(log2(n + 1)) evaluations. lower_bound, upper_bound, "search on the answer" and bisection of a real
// function are all this one loop with different predicates.
function partitionPoint(lo, hi, pred, steps) {   // first i in [lo, hi) with pred(i), or hi if none
    while (lo < hi) {
        const mid = lo + Math.floor((hi - lo) / 2);  // written so the sum cannot overflow fixed-width integers
        const p = pred(mid);
        if (steps) steps.push({ lo, hi, mid, p });
        if (p) hi = mid; else lo = mid + 1;
    }
    return lo;
}
// the same loop broken, for the demo: with lo = mid in place of lo = mid + 1, a range of one element that is false never gets
// shorter, and the loop runs for ever. Here it is stopped when the same range has come up three times; the result is null then
function partitionPointBroken(lo, hi, pred, steps) {
    let same = 1;
    while (lo < hi) {
        const mid = lo + Math.floor((hi - lo) / 2), p = pred(mid);
        steps.push({ lo, hi, mid, p });
        if (p) hi = mid; else { if (lo === mid && ++same > 3) return null; lo = mid; }
    }
    return lo;
}
const lowerBound = (a, x, steps) => partitionPoint(0, a.length, i => a[i] >= x, steps);   // first a[i] >= x
const upperBound = (a, x, steps) => partitionPoint(0, a.length, i => a[i] > x, steps);    // first a[i] > x
const countEqual = (a, x) => upperBound(a, x) - lowerBound(a, x);
// search on the answer: the smallest capacity that ships the packages, in order, within the given number of days.
// "Capacity c suffices" is monotone in c, so binary search over c, with a greedy check for each guess.
function daysNeeded(weights, cap) { let days = 1, load = 0; for (const w of weights) { if (load + w > cap) { days++; load = 0; } load += w; } return days; }
function minCapacity(weights, days) {
    const lo = Math.max(...weights), hi = weights.reduce((a, b) => a + b, 0);
    return partitionPoint(lo, hi + 1, c => daysNeeded(weights, c) <= days);
}
// bisection: a root of a continuous f with f(a) and f(b) of opposite signs, to a tolerance, halving each step
function bisect(f, a, b, tol = 1e-12) {
    let fa = f(a), n = 0;
    if (fa === 0) return { x: a, n };
    while (b - a > tol && n < 200) {
        const m = a + (b - a) / 2, fm = f(m); n++;
        if (fm === 0) return { x: m, n };
        if ((fm < 0) === (fa < 0)) { a = m; fa = fm; } else b = m;
    }
    return { x: a + (b - a) / 2, n };
}
// END core
