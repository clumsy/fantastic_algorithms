// BEGIN core
// Gray codes: an ordering of all 2^n bit strings in which neighbours differ in exactly one
// bit. The reflected binary Gray code of i is i xor (i >> 1); decoding takes the prefix xor
// of the bits from the top. The bit that changes at step i is the number of trailing zeros
// of i, the same rule that solves the Tower of Hanoi.
function gray(i) { return i ^ (i >>> 1); }
function grayInverse(g) { let i = 0; for (; g; g >>>= 1) i ^= g; return i; }
function flipAt(i) { return 31 - Math.clz32(i & -i); }   // the bit that changes from code i - 1 to code i

// Tower of Hanoi from the Gray code: step i moves disc flipAt(i); the smallest disc cycles
// one way, every other move is forced
function hanoi(n) {
    const pegs = [Array.from({ length: n }, (_, k) => n - 1 - k), [], []], moves = [];
    const dir = n % 2 ? 2 : 1;                    // where the smallest disc goes: 0 -> 2 -> 1 for odd n
    for (let i = 1; i < 2 ** n; i++) {
        const d = flipAt(i), from = pegs.findIndex(p => p[p.length - 1] === d);
        let to;
        if (d === 0) to = (from + dir) % 3;
        else to = [0, 1, 2].find(p => p !== from && (!pegs[p].length || pegs[p][pegs[p].length - 1] > d));
        pegs[to].push(pegs[from].pop()); moves.push([d, from, to]);
    }
    return { moves, pegs };
}

// every subset of n items, each step adding or removing one: here a subset with a given sum
function subsetsByGray(values, onSubset) {
    let mask = 0, sum = 0;
    onSubset(mask, sum);
    for (let i = 1; i < 2 ** values.length; i++) {
        const b = flipAt(i); mask ^= 1 << b;
        sum += mask & (1 << b) ? values[b] : -values[b];
        onSubset(mask, sum);
    }
}
// END core
