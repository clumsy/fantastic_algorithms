// BEGIN core
// The histogram method for 0/1 grids: sweep the rows top to bottom and keep, for each
// column, the run of ones ending at the current row. Every all-ones rectangle whose
// bottom edge is on this row stands on that histogram, so a one-row question about
// histograms, answered with a monotonic stack in O(cols), answers the grid question in
// O(rows * cols).
function histograms(grid, onRow = null) {         // calls onRow(r, h) for each row
    const cols = grid.length ? grid[0].length : 0, h = new Array(cols).fill(0);
    grid.forEach((row, r) => { for (let c = 0; c < cols; c++) h[c] = row[c] ? h[c] + 1 : 0; if (onRow) onRow(r, h); });
}

// rectangles with bottom-right corner at each column of one histogram:
// cnt[c] = sum over l <= c of min(h[l..c]) = cnt[p] + h[c] * (c - p), p the nearest lower bar on the left
function cornerCounts(h) {
    const cnt = new Array(h.length).fill(0), stack = [];
    for (let c = 0; c < h.length; c++) {
        while (stack.length && h[stack[stack.length - 1]] >= h[c]) stack.pop();
        const p = stack.length ? stack[stack.length - 1] : -1;
        cnt[c] = (p >= 0 ? cnt[p] : 0) + h[c] * (c - p);
        stack.push(c);
    }
    return cnt;
}

function countOnesRectangles(grid) {              // how many all-ones sub-rectangles
    let total = 0;
    histograms(grid, (r, h) => { for (const v of cornerCounts(h)) total += v; });
    return total;
}

function largestInHistogram(h) {                  // { area, left, right (exclusive), height }
    const stack = []; let best = { area: 0, left: 0, right: 0, height: 0 };
    for (let i = 0; i <= h.length; i++) {
        const cur = i < h.length ? h[i] : -1;
        while (stack.length && h[stack[stack.length - 1]] >= cur) {
            const top = stack.pop(), left = stack.length ? stack[stack.length - 1] + 1 : 0, area = h[top] * (i - left);
            if (area > best.area) best = { area, left, right: i, height: h[top] };
        }
        stack.push(i);
    }
    return best;
}

function largestOnesRectangle(grid) {             // { area, top, left, bottom, right }, bottom and right exclusive
    let best = { area: 0, top: 0, left: 0, bottom: 0, right: 0 };
    histograms(grid, (r, h) => { const b = largestInHistogram(h); if (b.area > best.area) best = { area: b.area, top: r + 1 - b.height, left: b.left, bottom: r + 1, right: b.right }; });
    return best;
}

function largestOnesSquare(grid) {                // the side of the largest all-ones square: the largest
    let best = 0;                                 // k with k bars of height >= k in a row, by the same stack
    histograms(grid, (r, h) => {
        const stack = [];
        for (let i = 0; i <= h.length; i++) {
            const cur = i < h.length ? h[i] : -1;
            while (stack.length && h[stack[stack.length - 1]] >= cur) {
                const top = stack.pop(), left = stack.length ? stack[stack.length - 1] + 1 : 0;
                best = Math.max(best, Math.min(h[top], i - left));
            }
            stack.push(i);
        }
    });
    return best;
}
// END core
