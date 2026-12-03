// BEGIN core
// Balls into bins: each ball goes to the least loaded of d random bins.
// With n balls in n bins the fullest bin holds about ln n / ln ln n balls for
// d = 1, but only about ln ln n / ln d for d >= 2.
function throwBalls(nBins, nBalls, d) {
    const load = new Int32Array(nBins);
    for (let b = 0; b < nBalls; b++) {
        let best = Math.floor(Math.random() * nBins);
        for (let i = 1; i < d; i++) {
            const c = Math.floor(Math.random() * nBins);
            if (load[c] < load[best]) best = c;
        }
        load[best]++;
    }
    return load;
}

function loadHistogram(load) {                  // histogram[k] = number of bins holding k balls
    const h = [];
    for (const l of load) h[l] = (h[l] || 0) + 1;
    for (let k = 0; k < h.length; k++) h[k] = h[k] || 0;
    return h;
}
// END core
