// BEGIN core
// The Countdown numbers game: combine some of the given numbers with + - * /
// (every intermediate result a positive integer, each number used at most once)
// to get as close as possible to a target. Dynamic programming over subsets:
// values[S] maps every value reachable from exactly the numbers in S to one
// expression for it, built from the values of two disjoint parts of S.
function countdownValues(nums, stats = null) {
    const n = nums.length, full = (1 << n) - 1, values = new Array(full + 1);
    for (let i = 0; i < n; i++) values[1 << i] = new Map([[nums[i], { v: nums[i] }]]);
    for (let S = 1; S <= full; S++) {
        if (values[S]) continue;                  // a single number
        const m = new Map(), low = S & -S;
        for (let A = (S - 1) & S; A > 0; A = (A - 1) & S) {
            if (!(A & low)) continue;             // each split {A, S - A} once: A holds S's lowest number
            const B = S ^ A;
            for (const [a, ea] of values[A]) for (const [b, eb] of values[B]) {
                if (stats) stats.pairs++;
                const add = (v, op, x, y) => { if (!m.has(v)) m.set(v, { v, op, x, y }); };
                add(a + b, '+', ea, eb);
                add(a * b, '×', ea, eb);
                if (a > b) add(a - b, '−', ea, eb); else if (b > a) add(b - a, '−', eb, ea);
                if (b > 1 && a % b === 0) add(a / b, '÷', ea, eb);
                if (a > 1 && b % a === 0) add(b / a, '÷', eb, ea);
            }
        }
        values[S] = m;
    }
    return values;
}

function countdown(nums, target, stats = null) {
    const values = countdownValues(nums, stats);
    let best = null;
    for (let S = 1; S < values.length; S++) for (const [v, e] of values[S])
        if (!best || Math.abs(v - target) < Math.abs(best.v - target)) best = e;
    return { value: best.v, expr: show(best), distinct: values.reduce((s, m) => s + (m ? m.size : 0), 0) };
}

const PREC = { '+': 1, '−': 1, '×': 2, '÷': 2 };
function show(e, parent = 0, right = false) {    // fewest brackets that keep the meaning
    if (!e.op) return String(e.v);
    const p = PREC[e.op], s = show(e.x, p, false) + ' ' + e.op + ' ' + show(e.y, p, true);
    return p < parent || (p === parent && right && (e.op === '−' || e.op === '÷' || parent === p)) ? '(' + s + ')' : s;
}

function evaluate(expr) {                        // check an expression string from show()
    const t = expr.replace(/×/g, '*').replace(/÷/g, '/').replace(/−/g, '-');
    if (!/^[\d\s+\-*/()]+$/.test(t)) throw new Error('bad expression');
    return Function('"use strict"; return (' + t + ');')();
}
// END core
