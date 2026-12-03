// BEGIN core
// Next permutation in lexicographic order, in place: find the longest
// non-increasing suffix, swap the element before it with the smallest larger
// element in the suffix, and reverse the suffix. Amortised O(1) steps per call;
// repeated values are handled, so multisets are enumerated without repeats.
function nextPermutation(a, cmp = (x, y) => (x < y ? -1 : x > y ? 1 : 0)) {
    let i = a.length - 2;
    while (i >= 0 && cmp(a[i], a[i + 1]) >= 0) i--;    // a[i+1..] is the longest non-increasing suffix
    if (i < 0) { a.reverse(); return false; }          // it was the last permutation; wrap to the first
    let j = a.length - 1;
    while (cmp(a[j], a[i]) <= 0) j--;                   // the rightmost element larger than a[i]
    [a[i], a[j]] = [a[j], a[i]];
    for (let l = i + 1, r = a.length - 1; l < r; l++, r--) [a[l], a[r]] = [a[r], a[l]];
    return true;
}

function* permutations(items) {                    // every distinct arrangement, in order
    const a = items.slice().sort((x, y) => (x < y ? -1 : x > y ? 1 : 0));
    do yield a.slice(); while (nextPermutation(a));
}
// END core
