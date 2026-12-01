"""The walk x -> x^2 + 1 for n = 8383 = 83 * 101, seen modulo the hidden factor 83."""
from math import gcd
N, P = 8383, 83
f = lambda x: (x * x + 1) % N
xs, x = [], 2
for _ in range(14):
    xs.append(x); x = f(x)
mod = [v % P for v in xs]
first = {}
for i, v in enumerate(mod):
    if v in first: mu, lam = first[v], i - first[v]; break
    first[v] = i
# Floyd: where tortoise and hare first agree modulo 83, the gcd reveals it
t, h, steps = 2, 2, 0
while True:
    t, h, steps = f(t), f(f(h)), steps + 1
    d = gcd(abs(t - h), N)
    if d != 1: break
with open("dot/rho.dot", "w") as out:
    out.write('digraph rho {\n  rankdir=LR;\n  node [shape=circle, fontname="Times", width=0.55, fixedsize=true, fontsize=12];\n')
    for i in range(mu + lam):
        hl = ', penwidth=2, color=red, fontcolor=red' if i == mu else ''
        out.write(f'  n{i} [label=<{mod[i]}<br/><font point-size="8" color="gray">x{i}={xs[i]}</font>>{hl}];\n')
    for i in range(mu + lam - 1):
        out.write(f"  n{i} -> n{i + 1};\n")
    out.write(f"  n{mu + lam - 1} -> n{mu} [constraint=false];\n}}\n")
print("mod 83:", mod, "tail", mu, "cycle", lam, "floyd steps", steps, "gcd", d)
