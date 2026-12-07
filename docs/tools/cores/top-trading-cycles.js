// BEGIN core
// Top trading cycles (Gale; Shapley and Scarf, 1974): n agents each own one indivisible item (a house) and rank
// all the items. Every remaining agent points at the owner of its favourite remaining item. Following pointers
// from anyone must eventually repeat, so there is at least one cycle; everyone on a cycle gets the item they
// point at and leaves with it. Repeat until no one is left. The result is the unique allocation in the core (no
// group can do better trading only among themselves), and no agent can gain by lying about its ranking (Roth, 1982).
// prefs[i]: item indices (item j is owned by agent j), best first. Returns the item each agent gets, and the rounds.
function topTradingCycles(prefs) {
    const n = prefs.length, alive = new Array(n).fill(true), got = new Array(n).fill(-1), ptr = new Array(n).fill(0), rounds = [];
    let left = n;
    while (left > 0) {
        const point = new Array(n).fill(-1);
        for (let i = 0; i < n; i++) if (alive[i]) { while (!alive[prefs[i][ptr[i]]]) ptr[i]++; point[i] = prefs[i][ptr[i]]; }
        const cycles = [], seen = new Array(n).fill(-1);
        for (let s = 0; s < n; s++) {
            if (!alive[s] || seen[s] >= 0) continue;
            let x = s;
            while (seen[x] < 0) { seen[x] = s; x = point[x]; }
            if (seen[x] === s) {             // found a new cycle through x
                const cyc = [x];
                for (let y = point[x]; y !== x; y = point[y]) cyc.push(y);
                cycles.push(cyc);
            }
        }
        rounds.push({ point: point.slice(), cycles });
        for (const cyc of cycles) for (const i of cyc) { got[i] = point[i]; alive[i] = false; left--; }
    }
    return { got, rounds };
}
// END core
