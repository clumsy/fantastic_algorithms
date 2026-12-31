// BEGIN core
// Largest rectangle in a histogram with a stack of increasing bars, O(n): when
// a lower bar arrives, every taller bar on the stack has found its right limit,
// and the bar below it on the stack is its left limit.
function largestRectangle(h) {                    // returns { area, left, right, height } with right exclusive
    const stack = [];                             // indices of bars with increasing heights
    let best = { area: 0, left: 0, right: 0, height: 0 };
    for (let i = 0; i <= h.length; i++) {
        const cur = i < h.length ? h[i] : -1;     // a sentinel of height -1 empties the stack at the end
        while (stack.length && h[stack[stack.length - 1]] >= cur) {
            const top = stack.pop(), height = h[top], left = stack.length ? stack[stack.length - 1] + 1 : 0;
            const area = height * (i - left);
            if (area > best.area) best = { area, left, right: i, height };
        }
        stack.push(i);
    }
    return best;
}

// largest all-ones rectangle in a 0/1 grid: a histogram per row, O(rows * cols)
function largestOnesRectangle(grid) {
    const cols = grid[0] ? grid[0].length : 0, h = new Array(cols).fill(0);
    let best = { area: 0, top: 0, left: 0, bottom: 0, right: 0 };
    grid.forEach((row, r) => {
        for (let c = 0; c < cols; c++) h[c] = row[c] ? h[c] + 1 : 0;   // run of ones ending at row r
        const b = largestRectangle(h);
        if (b.area > best.area) best = { area: b.area, top: r - b.height + 1, left: b.left, bottom: r + 1, right: b.right };
    });
    return best;
}
// the stack algorithm one push and one pop at a time, for the player
function largestRectangleSteps(h) {
    const stack = [], frames = [];
    let best = { area: 0, left: 0, right: 0, height: 0 };
    const snap = (line, i, cand, note) => frames.push({ line, i, stack: stack.slice(), cand, best: { ...best }, note });
    for (let i = 0; i <= h.length; i++) {
        const cur = i < h.length ? h[i] : -1;
        snap(0, i, null, i < h.length ? 'You come to house ' + (i + 1) + ' with ' + cur + ' floors.' : 'The street ends, so all who wait get their turn.');
        while (stack.length && h[stack[stack.length - 1]] >= cur) {
            const top = stack.pop(), height = h[top], left = stack.length ? stack[stack.length - 1] + 1 : 0, area = height * (i - left);
            const cand = { area, left, right: i, height };
            if (area > best.area) best = cand;
            snap(2, i, cand, 'House ' + (top + 1) + ' is done: ' + height + ' high and ' + (i - left) + ' wide makes ' + area + (best === cand ? ', the best so far.' : '.'));
        }
        if (i < h.length) { stack.push(i); snap(3, i, null, 'House ' + (i + 1) + ' waits.'); }
    }
    snap(4, h.length, null, 'The largest banner has ' + best.area + ' squares.');
    return frames;
}
// END core
