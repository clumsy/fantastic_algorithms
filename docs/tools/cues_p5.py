"""Margin cues, part P5: pictures beside paragraphs, posts 181 to 218 of posts.py. See cues_p1.py."""
import math
from cuelib import graph, tree, plot, points, grid, bars, cells, stack

B, Rd, G, O, Pu, Gy = "blue", "red", "darkgreen", "darkorange", "purple", "gray"


def P(section, anchor, drawing, caption):
    return (section, drawing, caption, anchor)


def _cumulative(seq):
    out, h = [(0, 0)], 0
    for i, s in enumerate(seq):
        h += s
        out.append((i + 1, h))
    return out


CUES = {
"merkle-tree": [
    P("consistency-proofs", "An append-only log publishes its root",
      tree("r(a!(c!(e!,f!),d!(g!,h!)),b(i(j*,k?)))", labels=False),
      "The old tree is a left part of the new one; a few hashes connect the two roots."),
],
"lamport-signatures": [
    P("merkle-signatures", "To sign many messages", tree("r*(a*(c,d*),b(e,f))", labels=False),
      "Many one-time keys under one Merkle root; each signature carries its path."),
],
"diffie-hellman": [
    P("choosing-the-group", "Even in a good group",
      stack(cells([B, B, B, B, B, B, None, None, None, None, None, None], size=12, gap=2),
            cells([Rd, None, Rd, None, Rd, None, Rd, None, Rd, None, Rd, None], size=12, gap=2)),
      "Baby steps one at a time, giant steps of the same size: they meet in about √q steps."),
    P("choosing-the-group", "Plain Diffie-Hellman authenticates nobody",
      graph("a:0,1 m:3,1 b:6,1 | a-m* m-b* m=red", labels=False, h=40),
      "A man in the middle runs two exchanges and relays everything."),
],
"rsa": [
    P("the-chinese-remainder-theorem", "Decryption can work modulo",
      stack(cells([B] * 12, size=10, gap=1), cells([Rd] * 6 + ["_"] * 6, size=10, gap=1), cells([G] * 6 + ["_"] * 6, size=10, gap=1)),
      "Two exponentiations on numbers half the size: about four times faster."),
],
"shamir-secret-sharing": [
    P("finite-fields", "Over the real numbers, shares leak", grid([".X..X.", "X..X..", "..X..X", ".X..X.", "X....X", "..XX.."], {"X": B}, h=80),
      "Modulo a prime, the curve's points are scattered: one share says nothing."),
],
"x25519": [
    P("the-montgomery-ladder", "Curves of this form", stack(cells([B, Rd, B, B, Rd, B, Rd, Rd], size=14), cells([G] * 8, size=14)),
      "One step per bit, the same work whatever the bit: nothing leaks through timing."),
],
"chacha20": [
    P("quarter-rounds", "The only mixing step is the quarter round",
      grid(["ABCD", "ABCD", "ABCD", "ABCD"], {"A": B, "B": Rd, "C": G, "D": O}, h=80),
      "Quarter rounds mix the columns, then the diagonals."),
    P("quarter-rounds", "A nonce must never be used twice", cells([[B, None, B, B, None], [Rd, Rd, None, Rd, None], [Pu, Rd, B, Pu, None]]),
      "Same keystream twice: XOR the ciphertexts and it cancels."),
],
"binary-search": [
    P("lower-and-upper-bounds", "the loop is lower bound", cells([None, None, B, B, B, None, None], mark=[2, 5]),
      "Lower bound: the first equal element. Upper bound: just past the last."),
    P("searching-on-the-answer", "The predicate need not come from an array", cells([Rd, Rd, Rd, Rd, G, G, G, G, G], mark=4),
      "Any condition that switches once from no to yes can be searched."),
],
"bfs-dfs": [
    P("edge-types", "A directed graph has a cycle exactly",
      graph("a:0,0 b:2,0 c:4,0 d:2,2 | a>b b>c c>d d>b* b=blue c=blue d=blue", labels=False, h=70),
      "A back edge to a vertex still on the stack closes a cycle."),
],
"binary-heap": [
    P("the-array-layout", "Fill a binary tree level by level",
      stack(tree("a!(b*(d*,e*),c(f,g))", labels=False), cells([B, Rd, None, Rd, Rd, None, None], size=16)),
      "Level by level into an array: the children of i are at 2i+1 and 2i+2."),
    P("building-a-heap-in-linear-time", "Floyd's method", bars([8, 4, 4, 2, 2, 2, 2, 1, 1, 1, 1, 1, 1, 1, 1], hi={k: B for k in range(7, 15)}),
      "Half the nodes are leaves and need no work; few nodes sift far."),
],
"dijkstra": [
    P("why-it-works", "Suppose", graph("s:0,1 a:2,0 u:5,0 x:2,2 | s-a! a-u! s-x x-u~ s=blue a=blue u=red", labels=False, h=70),
      "Any other way to u leaves the settled set by an edge no shorter."),
    P("the-priority-queue", "Special cases are faster", cells([[B, B, Rd, Rd, Rd], [None, None, None, None, None]]),
      "Weights 0 and 1: push to the front or the back of a deque."),
],
"avl-tree": [
    P("more-than-a-set", "Nodes can store more than heights", tree("a!(b(d,e),c!(f,g!))", labels=False),
      "Subtree sizes find the k-th key by walking down one path."),
],
"amortised-analysis": [
    P("shrinking-without-thrashing", "An array that also shrinks",
      plot([[(0, 4), (1, 5), (2, 4), (3, 5), (4, 4), (5, 5), (6, 4)], [(0, 8), (1, 16), (2, 8), (3, 16), (4, 8), (5, 16), (6, 8)]], 0, 6, h=70, colors=(B, Rd), axis=False),
      "Halving at half full: one push and one pop at the boundary each copy everything."),
],
"master-theorem": [
    P("the-three-cases", "The theorem does not cover everything", plot([lambda i: 1 / i], 1, 20, h=60, colors=(B,), fill=B),
      "Level costs shrink like 1/i: a harmonic sum, log log n."),
    P("changing-variables", "The van Emde Boas tree recurses", cells([[B] * 16, [B] * 4 + ["_"] * 12, [B] * 2 + ["_"] * 14], size=10, gap=1),
      "A square root of the size halves the number of bits."),
],
"prefix-sums": [
    P("counting-with-a-hash-map", "A range", plot([_cumulative([1, 2, -1, 3, -2, 1, 2])], 0, 7, h=70, colors=(B,), dots=[(1, 1, Rd), (4, 5, Rd)]),
      "Two prefix sums that differ by k mark a range summing to k."),
],
"greedy-exchange": [
    P("the-exchange-argument", "Take any order and two neighbours", stack(cells([B, B, Rd, Rd, Rd], size=16), cells([Rd, Rd, Rd, B, B], size=16)),
      "Swap two neighbours: only their own costs change."),
    P("when-greedy-fails", "The exchange argument is the test", stack(cells([B, B, B, B], size=18), cells([Rd, Rd, "_", "_"], size=18)),
      "Largest coin first can need more coins than the best change."),
],
"pigeonhole": [
    P("the-birthday-paradox", "all are in different boxes with probability",
      plot([lambda k: 1 - math.exp(-k * k / 730)], 0, 60, h=70, colors=(B,), hlines=[0.5], vlines=[23]),
      "With 365 days, 23 people already give even odds of a shared birthday."),
    P("finding-a-collision", "To find a collision of a hash", graph("a:0,2 b:1.5,2 c:3,2 d:4.2,1 e:5.4,2 f:4.2,3 | a>b b>c c>d d>e e>f f>c c=red", labels=False, h=90),
      "Iterating a hash enters a cycle; the entry point is a collision."),
],
"lp-duality": [
    P("weak-and-strong-duality", "Weak duality is the one-line argument", plot([lambda t: 3 + 2 * math.exp(-t), lambda t: 3 - 2 * math.exp(-t)], 0, 4, h=70, colors=(Rd, B), hlines=[3]),
      "Dual values come down from above, primal values go up from below; they meet at the optimum."),
    P("prices-games-and-matchings", "In a zero-sum game with payoff matrix", grid(["BRB", "RBR", "BRB"], {"B": B, "R": Rd}, h=70),
      "A mixed strategy for each player: the two guarantees are equal."),
],
"monte-carlo": [
    P("when-it-fails", "Everything above assumes a finite variance",
      plot([[(i, (1 / (1 + 0.1 * i)) * (0.3 if i % 9 else 3)) for i in range(60)]], 0, 60, h=70, colors=(Rd,)),
      "Heavy tails: one huge sample keeps resetting the average."),
],
"entropy": [
    P("codes-and-the-kraft-inequality", "A prefix code gives each symbol", tree("r(a!,b(c!,d(e!,f!)))", labels=False),
      "Codewords at the leaves: none is the start of another."),
    P("counting-bounds", "The same argument bounds algorithms", tree("r(a(b,c),d(e,f))", labels=False),
      "N answers need N leaves, so some path asks log N questions."),
],
"arithmetic-coding": [
    P("finite-precision", "The exact interval needs more and more digits",
      stack(cells([None, None, B, B, B, B, None, None], size=16), cells([B, B, B, B, B, B, B, B], size=16)),
      "When the interval lies in one half, send a bit and double it."),
],
"lz77-deflate": [
    P("the-deflate-format", "A dynamic block sends its two Huffman codes", tree("r(a!,b(c!,d!))", labels=False),
      "Code lengths alone fix a canonical code."),
],
"hamming-codes": [
    P("distance", "The Hamming distance between two bit strings", points([(0.2, 0.5), (0.8, 0.5)], circle=((0.25, 0.5), 0.25), colors={0: B, 1: B}, r=4, h=80, box=(0, 1, 0.2, 0.8)),
      "Codewords far apart: a received word near one is closer to it than to any other."),
    P("one-more-parity-bit", "When errors come in bursts", cells([B, B, Rd, Rd, Rd, Rd, B, B, B]),
      "A burst ruins one block, so interleave or use byte codes."),
],
"reed-solomon": [
    P("erasures", "When the bad positions are already known", cells([B, B, None, B, B, None, B, G, G]),
      "A known missing byte costs one check byte, an unknown error two."),
],
"coloured-noise": [
    P("pink", "No finite filter integrates", cells([[B] * 16, [Rd, Rd, None, None] * 4, [G] * 4 + [None] * 4 + [G] * 4 + [None] * 4], size=10, gap=1),
      "Rows updated at halving rates; their sum is pink."),
    P("any-slope", "Spectral synthesis makes any colour exactly", plot([lambda f: f ** -1, lambda f: f ** -2], 0.1, 3, y0=0, y1=10, h=70, colors=(Pu, Rd)),
      "Pick the amplitude for each frequency, then transform back."),
],
"bellman-ford": [
    P("negative-cycles", "Negative cycles have uses", graph("a:0,2 b:2,0 c:4,2 | a>b* b>c* c>a* a=red b=red c=red", labels=False, h=70),
      "A cycle whose rates multiply to more than one is free money."),
],
"floyd-warshall": [
    P("negative-weights", "Negative edges need no special care", grid(["X...", ".X..", "..R.", "...X"], {"X": B, "R": Rd}, h=70),
      "A negative cycle shows up on the diagonal."),
],
"minimum-spanning-tree": [
    P("three-algorithms", "needs tie-breaking to be safe", graph("a:0,0 b:3,0 c:1.5,2 | a-b* b-c* c-a a=blue b=blue c=blue", labels=False, h=60),
      "Two fragments picking two equal edges can close a cycle."),
],
"newtons-method": [
    P("several-unknowns", "the tangent line becomes the Jacobian", grid(["XXX", "XXX", "XXX"], {"X": B}, h=60),
      "In n unknowns each step solves a linear system."),
],
"inclusion-exclusion": [
    P("colouring", "Can the vertices of a graph be coloured",
      graph("a:0,0 b:2,0 c:4,0 d:1,2 e:3,2 | a-b b-c a-d b-d b-e c-e a=blue c=blue e=blue b=red d=darkgreen", labels=False, h=70),
      "Each colour class is an independent set."),
],
"simulated-annealing": [
    P("the-acceptance-rule", "compute", plot([lambda d: math.exp(-d / 1.0), lambda d: math.exp(-d / 0.3)], 0, 4, h=70, colors=(Rd, B)),
      "Worse moves accepted with chance e^(−Δ/T): often when hot, rarely when cold."),
],
"catalan-numbers": [
    P("the-reflection", "Write", plot([_cumulative([1, 1, -1, 1, -1, -1, 1, -1])], 0, 8, h=60, colors=(B,), hlines=[0]),
      "Balanced brackets are paths that never dip below zero."),
],
"random-number-generators": [
    P("xorshift-and-xoshiro", "Marsaglia's xorshift", cells([[B, None, B, B, None, B, None, None], [None, None, B, None, B, B, None, B]]),
      "Shift and XOR: each output bit is a fixed parity of state bits."),
],
"durand-kerner": [
    P("when-to-stop", "A guess cannot be closer to a root",
      plot([lambda i: max(-2 * i, -13)], 0, 8, h=60, colors=(B,), hlines=[-13], axis=False),
      "The error falls fast until it meets the rounding floor."),
],
"johnson-lindenstrauss": [
    P("one-length", "Let", plot([lambda x: math.exp(-(x - 1) ** 2 * 18)], 0, 2, h=70, colors=(B,), vlines=[1]),
      "Squared lengths after projection pile up near the true length."),
],
}
