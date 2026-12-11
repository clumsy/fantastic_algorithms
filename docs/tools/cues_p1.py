"""Margin cues, part P1: small pictures beside the paragraphs where a picture helps, posts 1 to 45 of posts.py.
Each entry is (section, drawing, caption, anchor), the anchor being the opening words of the paragraph.
Pictures only; the caption carries the words. See cues.py."""
import math
from cuelib import graph, tree, plot, points, grid, bars, cells, stack

B, Rd, G, O, Pu, Gy = "blue", "red", "darkgreen", "darkorange", "purple", "gray"


def P(section, anchor, drawing, caption):
    return (section, drawing, caption, anchor)


CUES = {
"dynamic-programming": [
    P("introduction", "There's one idea underneath", graph("a:2,0 b:1,1 c:3,1 d:2,2 | a>b a>c b>d c>d d=red", labels=False, h=80),
      "Two routes reach the same subproblem: solve it once."),
    P("the-recipe", "The first question is the hard one", cells([[B, B, B, None, None], ["_", "_", Rd, "_", "_"]]),
      "A good state is all the future needs to know about the past."),
    P("subsets-and-digits", "Bitmask DP.", cells([B, None, B, B, None, B]),
      "The set of items used so far, as bits of one number."),
    P("subsets-and-digits", "Digit DP.", tree("a(b(c,d),e(f,g),h)", labels=False),
      "Build the number digit by digit, tracking only what the property needs."),
],
"reservoir-sampling": [
    P("the-problem", "Suppose items", cells([B, B, B, B, B, B, B, B, B, None, None, None]),
      "Items arrive one at a time, and we never learn how many are coming."),
    P("weighted-sampling", "If items carry weights", bars([1, 4, 2, 1, 3], hi={1: B, 4: B}),
      "Heavier items should be sampled more often."),
],
"alias-method": [
    P("the-problem", "The usual approach builds", cells([B, B, B, Rd, Rd, G, O, O, O, O], mark=5),
      "Cumulative sums: one random point, then a binary search for its interval."),
],
"majority-vote": [
    P("the-problem", "Given a sequence", cells([B, Rd, B, G, B, B, B, O, B]),
      "Is one item more than half the sequence?"),
    P("guarantees", "Each decrement step throws away", bars([7, 4, 2, 1], hi={0: B}, line=3.3),
      "Anything above n/k survives every round of decrements."),
],
"morris-counter": [
    P("counting-the-exponent", "An exact counter that reaches", cells([B, B, B, B, B, B, B, B, B, B, None, None, B, B, B, None]),
      "An exact count needs log n bits; its exponent needs only log log n."),
    P("why-its-unbiased", "Each event adds exactly", plot([lambda n: n, lambda n: n + 0.7 * n * math.sin(n / 7)], 0, 60, h=80, colors=(B, Gy)),
      "Each estimate is noisy, but on average it is exactly the count."),
],
"sparse-set": [
    P("bit-vectors", "The usual set of small integers", cells([None, B, None, None, B, None, B, None, None, None, None, B]),
      "A bit vector: one bit per possible element, all of which must be cleared."),
],
"rendezvous-hashing": [
    P("the-problem", "The trouble starts when", cells([[B, Rd, G, O, B, Rd, G, O], [B, Rd, G, B, Rd, G, B, Rd]]),
      "Hash mod n: changing n moves almost every key."),
    P("compared-with-consistent-hashing", "Consistent hashing places servers", points([(0.5 + 0.4 * math.cos(t), 0.5 + 0.4 * math.sin(t)) for t in (0.3, 1.6, 2.7, 4.1, 5.3)], circle=((0.5, 0.5), 0.4), h=100, colors={0: B, 2: Rd}),
      "Consistent hashing: servers on a ring, each key goes clockwise to the next."),
],
"floyd-sampling": [
    P("why-its-uniform", "The collision rule is what balances", cells([None, B, None, B, None, None, Rd], mark=6),
      "A collision hands its probability to the newest number."),
],
"welford": [
    P("merging", "The last term is the spread", plot([lambda x: math.exp(-(x - 0.3) ** 2 * 80), lambda x: 0.8 * math.exp(-(x - 0.7) ** 2 * 80)], 0, 1, h=70, colors=(B, Rd)),
      "Two groups: the spread within each, plus the spread between them."),
],
"timing-wheels": [
    P("the-problem", "A network server may have", cells([B, B, B, B, B, B, B, B, B, B, B, B, B, B, B, B], size=10),
      "Millions of timers, and most are cancelled before they fire."),
],
"count-min": [
    P("the-guarantee", "Take one row", bars([2, 9, 1, 3, 2, 1], hi={1: Rd}),
      "Other items spread over w columns, so one counter collects little on average."),
    P("conservative-update", "A cheap improvement", bars([5, 7, 5], hi={0: B, 2: B}),
      "Raise only the counters that are below the new estimate."),
],
"z-algorithm": [
    P("pattern-search", "To find a pattern", cells([B, B, B, "gray", None, B, B, B, None, None]),
      "Pattern, separator, text: a match is a Z value as long as the pattern."),
],
"cuckoo-hashing": [
    P("buckets-and-filters", "The $50\\%$ limit is the main weakness", cells([[B, B, B, B], [B, B, B, None], [B, B, None, None]], size=18),
      "Buckets of four slots push the load from 50% to about 95%."),
],
"karger-min-cut": [
    P("why-it-often-works", "Fix one minimum cut", graph("v:2,1 a:0,0 b:4,0 c:0,2 d:4,2 | v-a v-b v-c v-d v=blue", labels=False, h=80),
      "Every vertex has at least k edges, so there are many edges and few in the cut."),
],
"cycle-detection": [
    P("pollard-rho", "We can't see the sequence mod", graph("a:0,2 b:1.5,2 c:3,2 d:4.2,1 e:5.4,2 f:4.2,3 | a>b b>c c>d d>e e>f f>c", labels=False, h=90),
      "Modulo the hidden prime the walk already cycles."),
],
"treap": [
    P("implicit-treaps", "The keys don't have to be stored", cells([B, B, B, Rd, Rd, G, G, G]),
      "Keys by position: the tree is an array that splits and joins in O(log n)."),
],
"hungarian": [
    P("the-algorithm", "If no such path exists", grid(["X...", ".X..", "..X.", "...."], {"X": G}, h=80),
      "No path along the zeros: lower the costs until a new zero appears."),
],
"suffix-array": [
    P("searching", "To find a pattern", cells([[None], [None], [B], [B], [B], [None], [None]], size=16),
      "The matching suffixes sit together: two binary searches find them."),
    P("building-sa", "Comparing suffixes directly costs", cells([[B, Rd], [B, Rd, G, O]], size=20),
      "Sort by 1, 2, 4, 8 characters: each round pairs two ranks from the last."),
],
"perfect-hashing": [
    P("lookup", "To find a key's index", cells([B, None, B, B, Rd, None, B], mark=4),
      "A key's number is the count of set bits before its own."),
],
"van-emde-boas": [
    P("successor", "Each case makes at most one recursive call", bars([64, 32, 16, 8, 4], hi={0: B}),
      "Each step halves the number of bits: about log log U steps."),
],
"fenwick-tree": [
    P("the-trade-off", "There are two obvious ways", stack(cells([B, B, B, B, B, B, B, B]), cells([B, Rd, B, Rd, B, Rd, B, Rd])),
      "Plain values make sums slow; plain prefix sums make updates slow."),
],
"wavelet-tree": [
    P("ranges-map-to-ranges", "The tree works because", stack(cells([None, None, B, B, B, None, None, None]), cells(["_", B, B, None, None, "_", "_", "_"])),
      "A range of positions at one level maps to a range at the next."),
],
"myers-bit-parallel": [
    P("the-step", "Each cell's new difference depends", cells([[B], [B], [Rd], [Rd], [Rd], [None]], size=16),
      "An addition's carry runs down the column, doing the work of a loop."),
],
"lyndon-factorization": [
    P("least-rotation", "The smallest rotation of", points([(0.5 + 0.4 * math.cos(2 * math.pi * k / 7 - math.pi / 2), 0.5 + 0.4 * math.sin(2 * math.pi * k / 7 - math.pi / 2)) for k in range(7)], h=100, colors={3: Rd}),
      "Cyclic strings compare by their smallest rotation."),
],
"minhash": [
    P("jaccard-similarity", "Turn each document into a set", cells([[B, B, B, B, B, None], [None, B, B, B, B, B]]),
      "Overlapping runs of words; similarity is the share they have in common."),
],
"weighted-reservoir": [
    P("why-it-works", "$u^{1/w}$ has", plot([lambda t: t ** 1, lambda t: t ** 4], 0, 1, h=80, colors=(Gy, B)),
      "The largest key wins with probability proportional to its weight."),
],
"patience-sorting": [
    P("finishing-the-sort", "Each pile's top card is its smallest", stack(cells([B, B, B, B]), cells([Rd, Rd, Rd, "_"]), cells([G, G, "_", "_"])),
      "The piles are already sorted: merge them."),
],
"ternary-search": [
    P("on-arrays", "For an array that rises and then falls", bars([1, 3, 5, 7, 8, 6, 4, 2], hi={4: Rd}),
      "On an array, binary search on the slope finds the peak."),
],
"manacher": [
    P("radii", "For each position", cells([None, B, B, Rd, B, B, None]),
      "The radius at each centre: how far the palindrome reaches."),
],
"quotient-filter": [
    P("quotient-and-remainder", "Hash each key", cells([B, B, B, Rd, Rd, Rd, Rd, Rd]),
      "The top bits pick a slot; only the rest is stored there."),
],
"space-saving": [
    P("guarantees", "The counts always add up", bars([9, 6, 3, 2], hi={3: Rd}, line=2),
      "Each count is too high by at most the smallest counter."),
],
"kahan-summation": [
    P("neumaier", "Kahan's version assumes", bars([1, 9, 1], hi={1: Rd}),
      "A term bigger than the running sum needs its error taken from the other side."),
],
"bresenham": [
    P("all-directions", "The same error-term idea draws circles", points([(0.5 + 0.4 * math.cos(t / 10), 0.5 + 0.4 * math.sin(t / 10)) for t in range(0, 63, 3)], h=110, r=2.5),
      "The same error term draws circles, one eighth at a time."),
],
"pi-spigot": [
    P("converting-to-decimal", "To get the first decimal digit", cells([Rd, B, B, B, B, B, B, B]),
      "Multiply by ten, carry right to left; the digit falling out is the next one."),
],
"rope": [
    P("balance", "Appending one character at a time", tree("a(b,c(d,e(f,g(h,i))))", labels=False, dy=22),
      "Appending one character at a time makes the tree lean."),
],
"skew-heap": [
    P("why-it-works", "Meld costs the length", tree("a(b(c(d,e),f),g)", labels=False),
      "Swapping moves long right spines to the left."),
],
"splay-tree": [
    P("why-it-works", "Sleator and Tarjan give each node", tree("a(b(c(d,e),f),g)", labels=False),
      "A deep access pays for itself by halving the path it walked."),
],
"link-cut-tree": [
    P("link-cut-evert", "To answer about an arbitrary path", tree("u*(a*(b*(v*),c),d)", labels=False),
      "Make u the root; the path to v is then the root path."),
],
"bloomier-filter": [
    P("keys-outside", "A key that was never inserted", cells([None, B, None, None, B, None, B, None, None], mark=[1, 4, 6]),
      "A key never inserted XORs three cells into garbage; check bits catch it."),
],
}
