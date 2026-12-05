// BEGIN core
// Bertsekas' auction algorithm for the assignment problem: n bidders, n objects, benefit a[i][j]
// for giving object j to bidder i; maximise the total. Objects carry prices. An unassigned bidder
// finds the object with the best value a[i][j] - p[j], and bids for it, raising its price by the
// gap to the second-best value plus eps; the previous owner becomes unassigned. With integer
// benefits scaled by n + 1 and eps = 1, the final assignment is optimal. Scaling eps down in
// rounds (eps-scaling) makes it fast; one round is shown here.
function auction(a, onBid = null) {
    const n = a.length, K = n + 1, owner = new Array(n).fill(-1), obj = new Array(n).fill(-1), price = new Array(n).fill(0);
    const queue = [...Array(n).keys()];
    let bids = 0;
    while (queue.length) {
        const i = queue.shift();
        let best = -1, v1 = -Infinity, v2 = -Infinity;
        for (let j = 0; j < n; j++) { const v = a[i][j] * K - price[j]; if (v > v1) { v2 = v1; v1 = v; best = j; } else if (v > v2) v2 = v; }
        if (n === 1) v2 = v1;
        const inc = v1 - v2 + 1, old = owner[best];
        price[best] += inc; bids++;
        if (old >= 0) { obj[old] = -1; queue.push(old); }
        owner[best] = i; obj[i] = best;
        if (onBid) onBid({ i, j: best, inc, old, price: price.slice(), obj: obj.slice() });
    }
    const total = obj.reduce((s, j, i) => s + a[i][j], 0);
    return { obj, total, price, bids };
}

function bestAssignmentBrute(a) {                 // try all n! assignments
    const n = a.length, used = new Array(n).fill(false);
    let best = -Infinity;
    const go = (i, s) => { if (i === n) { best = Math.max(best, s); return; } for (let j = 0; j < n; j++) if (!used[j]) { used[j] = true; go(i + 1, s + a[i][j]); used[j] = false; } };
    go(0, 0);
    return best;
}
// END core
