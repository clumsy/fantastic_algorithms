// BEGIN core
// Runge-Kutta methods for y' = f(t, y): a step samples the slope at a few points inside the step and combines them
// so that the error per step is O(h^(p+1)), and over a fixed interval O(h^p). Euler is order 1, the midpoint method 2,
// the classical RK4 of Runge (1895) and Kutta (1901) order 4. An embedded pair (Dormand and Prince, 1980) computes a
// 5th- and a 4th-order answer from the same slopes; their difference estimates the error and sets the next step size.
// Vectors are arrays; f returns an array.
const axpy = (y, h, k) => y.map((v, i) => v + h * k[i]);
function eulerStep(f, t, y, h) { return axpy(y, h, f(t, y)); }
function midpointStep(f, t, y, h) { const k1 = f(t, y); return axpy(y, h, f(t + h / 2, axpy(y, h / 2, k1))); }
function rk4Step(f, t, y, h) {
    const k1 = f(t, y), k2 = f(t + h / 2, axpy(y, h / 2, k1)), k3 = f(t + h / 2, axpy(y, h / 2, k2)), k4 = f(t + h, axpy(y, h, k3));
    return y.map((v, i) => v + h / 6 * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]));
}
// a fixed-step integration from t0 to t1 in n steps; returns the end value and the number of slope evaluations
function integrate(step, evals, f, t0, y0, t1, n) { let y = y0.slice(); const h = (t1 - t0) / n; for (let k = 0; k < n; k++) y = step(f, t0 + k * h, y, h); return { y, evals: evals * n }; }
// the Dormand-Prince 5(4) pair, the default of MATLAB's ode45 and SciPy's RK45
const DP_A = [[], [1 / 5], [3 / 40, 9 / 40], [44 / 45, -56 / 15, 32 / 9], [19372 / 6561, -25360 / 2187, 64448 / 6561, -212 / 729], [9017 / 3168, -355 / 33, 46732 / 5247, 49 / 176, -5103 / 18656], [35 / 384, 0, 500 / 1113, 125 / 192, -2187 / 6784, 11 / 84]];
const DP_C = [0, 1 / 5, 3 / 10, 4 / 5, 8 / 9, 1, 1];
const DP_B5 = [35 / 384, 0, 500 / 1113, 125 / 192, -2187 / 6784, 11 / 84, 0];
const DP_B4 = [5179 / 57600, 0, 7571 / 16695, 393 / 640, -92097 / 339200, 187 / 2100, 1 / 40];
function rk45(f, t0, y0, t1, tol = 1e-8, h = (t1 - t0) / 100) {
    let t = t0, y = y0.slice(), evals = 0, accepted = 0, rejected = 0;
    const path = [[t, y.slice()]];
    while (t < t1) {
        if (t + h > t1) h = t1 - t;
        const k = [];
        for (let s = 0; s < 7; s++) { let ys = y.slice(); for (let j = 0; j < s; j++) ys = axpy(ys, h * DP_A[s][j], k[j]); k.push(f(t + DP_C[s] * h, ys)); }
        evals += 7;
        const y5 = y.map((v, i) => v + h * DP_B5.reduce((a, b, s) => a + b * k[s][i], 0)), y4 = y.map((v, i) => v + h * DP_B4.reduce((a, b, s) => a + b * k[s][i], 0));
        const err = Math.sqrt(y5.reduce((a, v, i) => a + ((v - y4[i]) / (tol * (1 + Math.abs(v)))) ** 2, 0) / y.length);
        if (err <= 1) { t += h; y = y5; accepted++; path.push([t, y.slice()]); } else rejected++;
        h *= Math.min(5, Math.max(0.2, 0.9 * Math.pow(err || 1e-10, -1 / 5)));   // the step that would make err about 1
    }
    return { y, evals, accepted, rejected, path };
}
// velocity Verlet for x'' = a(x): not more accurate per step than RK4, but symplectic, so the energy of an orbit
// oscillates instead of drifting
function verlet(a, x0, v0, h, n) {
    let x = x0.slice(), v = v0.slice(), acc = a(x);
    for (let k = 0; k < n; k++) { const vh = axpy(v, h / 2, acc); x = axpy(x, h, vh); acc = a(x); v = axpy(vh, h / 2, acc); }
    return { x, v };
}
// END core
