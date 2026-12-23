"""Write find.html: a tree of yes-or-no questions that leads from a problem to the posts that solve it.

TREE below is the source. A question is (question, yes, no); an answer is a list of (post, when to take it). The page
holds the whole tree as nested lists, and find.js asks its questions one at a time. Every post must be an answer
somewhere, and may be one in several places, since the same problem can be described in more than one way.
"""
import html
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS)
from posts import POSTS            # noqa: E402
from sitepage import write_page    # noqa: E402

# ---- things joined to each other
TREES = ("Do you ask about the way between two places in the tree?",
    ("Are branches cut off and joined on again in between?",
        [("link-cut-tree", "paths in a forest that keeps changing"),
         ("offline-dynamic-connectivity", "only whether two places are connected, with every change known in advance")],
        ("Do you add up or change values along the way?",
            [("heavy-light", "sums, maxima and updates along any path"),
             ("centroid-decomposition", "counting the paths of a given length in the whole tree")],
            [("lowest-common-ancestor", "where two paths meet, and how far apart two places are"),
             ("virtual-tree", "only a few places of a huge tree matter")])),
    ("Do you want to count trees, number them or draw one at random?",
        [("prufer-code", "a tree as a short row of numbers, and how many trees there are"),
         ("matrix-tree", "how many spanning trees a graph has"),
         ("wilson", "a random spanning tree, each equally likely"),
         ("catalan-numbers", "how many shapes a binary tree can have")],
        ("Do you want to build the tree yourself, as cheap to use as possible?",
            [("huffman-coding", "frequent items near the root, so that their codes are short"),
             ("optimal-bst", "a search tree for known search counts")],
            [("morris-traversal", "walk through a binary tree without a stack"),
             ("bfs-dfs", "walk through any tree or graph")])))

ROUTES = ("Must the route pass through every place, or along every road?",
    ("Along every road?",
        [("eulerian-tour", "each road exactly once"),
         ("chinese-postman", "some roads have to be walked twice, as few as possible")],
        [("held-karp", "the best round trip, for up to about twenty places"),
         ("simulated-annealing", "a good round trip for hundreds of places"),
         ("minimum-spanning-tree", "a round trip at most twice as long as the best, quickly")]),
    ("Does every step cost the same, or some of them nothing?",
        [("bfs-dfs", "every step costs the same"),
         ("zero-one-bfs", "steps cost either nothing or one"),
         ("shortest-cycle", "the shortest way back to where you started"),
         ("flood-fill", "everything you can reach on a grid")],
        ("Can a step have a negative cost, so that taking it pays?",
            [("bellman-ford", "from one place, and it notices cycles that pay for ever"),
             ("floyd-warshall", "between all pairs of places"),
             ("min-mean-cycle", "the cycle with the smallest average cost")],
            ("Do you have one goal, and an idea of how far away it still is?",
                [("a-star", "it heads for the goal and leaves the rest alone")],
                [("dijkstra", "from one place to all others"),
                 ("floyd-warshall", "between all pairs, when there are many roads")]))))

PAIRS = ("Does everyone have wishes of their own, so that two could run off together?",
    [("gale-shapley", "two sides, such as students and colleges"),
     ("stable-roommates", "one group, where anyone can be paired with anyone"),
     ("top-trading-cycles", "everyone already owns something and wants to trade")],
    ("Are there two separate sides, such as people and jobs?",
        ("Is one pair worth more than another?",
            [("hungarian", "the best assignment, with a proof that it is the best"),
             ("auction-algorithm", "the same by bidding, and easy to run in parallel"),
             ("min-cost-flow", "when a job can take several people")],
            ("Do they arrive one by one and have to be paired at once?",
                [("online-matching", "without knowing who comes next")],
                [("hopcroft-karp", "as many pairs as possible"),
                 ("dilworth", "the fewest chains that cover an ordering")])),
        ("Is one pair worth more than another?",
            [("weighted-matching", "the pairs with the largest total"),
             ("b-matching", "when some may have more than one partner")],
            [("blossom", "as many pairs as possible, in any graph"),
             ("micali-vazirani", "the same for very large graphs"),
             ("tutte-matrix", "only how many pairs there can be, with random numbers")])))

FLOWS = ("Are you looking for the weak spot, where few links hold it together?",
    ("Can a single broken link or machine be enough to split it?",
        [("biconnected-components", "every link and every vertex that must not fail")],
        ("Should it split two given places from each other?",
            [("dinic", "the smallest cut between two places is the largest flow"),
             ("push-relabel", "the same for dense networks")],
            [("stoer-wagner", "the lightest cut of all, for certain"),
             ("karger-min-cut", "the same with random choices, in a few lines"),
             ("gomory-hu", "the smallest cut between every pair at once")])),
    ("Does every unit that passes cost something?",
        [("min-cost-flow", "as much as needed, as cheaply as possible")],
        ("Must some links carry at least a certain amount?",
            [("flows-with-lower-bounds", "a minimum as well as a maximum on every link")],
            [("dinic", "as much as possible from one place to another"),
             ("push-relabel", "the same for dense networks")])))

NETWORK = ("Is it a tree, with only one way between any two places, like a family tree or folders?",
    TREES,
    ("Are you looking for a route: the shortest, the cheapest, or one that goes everywhere?",
        ROUTES,
        ("Do you want to pair things up, such as people and jobs?",
            PAIRS,
            ("Does something flow through it, or do you want to cut it apart?",
                FLOWS,
                ("Do you want to know what is connected, or connect everything cheaply?",
                    ("Do the links go one way only?",
                        [("tarjan-scc", "groups in which everyone can reach everyone"),
                         ("directed-mst", "the cheapest links by which one place reaches all others")],
                        ("Do links disappear again?",
                            [("offline-dynamic-connectivity", "every change is known in advance"),
                             ("link-cut-tree", "changes come one at a time, in a forest")],
                            [("minimum-spanning-tree", "connect everything as cheaply as possible"),
                             ("union-find", "whether two things are connected, while links are added")])),
                    ("Are you looking for groups, colours, or a few that cover all the others?",
                        [("bron-kerbosch", "groups in which everybody knows everybody"),
                         ("edge-colouring", "rounds in which nobody plays twice"),
                         ("approximation-algorithms", "a small set that covers everything"),
                         ("inclusion-exclusion", "how few colours a small graph needs")],
                        [("pagerank", "which places are the most important"),
                         ("bfs-dfs", "an order in which nothing comes before what it needs"),
                         ("line-graphs", "when the links themselves are what you study"),
                         ("partition-refinement", "which states behave the same")]))))))

# ---- shapes and pictures
PICTURES = ("Should the computer invent it: a landscape, a plant, a fractal?",
    ("Is it a landscape, a cloud or another rough surface?",
        [("fractal-noise", "smooth and repeatable at any point"),
         ("diamond-square", "a whole square of terrain at once"),
         ("coloured-noise", "how rough it is, in one number")],
        ("Should it grow, like a plant or a crystal?",
            [("l-systems", "plants from a few rules"),
             ("diffusion-limited-aggregation", "frost and lightning from chance alone")],
            [("mandelbrot", "zooming into the best-known fractal"),
             ("chaos-game", "ferns and triangles from random jumps"),
             ("hilbert-curve", "one line that visits every pixel"),
             ("box-counting", "measuring how wrinkled a shape is")])),
    ("Should the picture get smaller, or use fewer colours or bytes?",
        [("discrete-cosine-transform", "fewer bytes, as in JPEG"),
         ("haar-wavelet", "fewer bytes, with sharp edges"),
         ("seam-carving", "narrower, without squeezing anyone"),
         ("dithering", "only black and white dots"),
         ("k-means", "only a few colours")],
        [("bresenham", "draw a straight line in pixels"),
         ("flood-fill", "colour or count connected areas"),
         ("histogram-method", "the largest free rectangle in a grid"),
         ("poisson-disk", "scatter dots so that none are too close")]))

SHAPES = ("Are you looking for points that are close to each other, or to a given place?",
    ("Does each point have many coordinates, say more than twenty?",
        [("johnson-lindenstrauss", "make it fewer first, with the distances nearly unchanged"),
         ("minhash", "similar sets, such as pages with the same words"),
         ("k-means", "sort them into groups")],
        [("kd-tree", "the nearest point, asked many times"),
         ("closest-pair", "the two closest points, once"),
         ("delaunay", "who is whose neighbour, for all of them"),
         ("hilbert-curve", "an order that keeps neighbours together on the disk")]),
    ("Do you want to wrap up a set of points, or find the outermost ones?",
        [("convex-hull", "a rubber band around points in the plane"),
         ("convex-hull-3d", "the same in space"),
         ("welzl", "the smallest circle around them"),
         ("rotating-calipers", "the narrowest strip or the smallest box around them"),
         ("pareto-front", "those that nobody beats in everything"),
         ("manhattan-distance", "the two that are furthest apart along streets")],
        ("Does it start with a polygon, a shape with corners?",
            ("Do you ask whether a point or a line hits it?",
                [("polygon-area", "a point and any polygon"),
                 ("point-in-convex-polygon", "a point and a convex polygon with many corners"),
                 ("line-convex-polygon", "a line and a convex polygon")],
                [("polygon-area", "how large it is"),
                 ("polygon-operations", "cut it, balance it or merge several"),
                 ("half-plane-intersection", "what is left between many straight cuts"),
                 ("minkowski-sum", "grow it by the shape of another"),
                 ("lattice-points", "how many grid points lie inside")]),
            ("Do things overlap or cross?",
                [("union-of-intervals", "stretches of time or of a line"),
                 ("interval-tree", "which stretches contain a given moment, asked many times"),
                 ("rectangle-union", "the area that rectangles cover together"),
                 ("segment-intersection", "whether any two lines cross"),
                 ("circles", "circles with lines or with each other")],
                [("dot-and-cross", "left or right, angles, distances: the basic tools"),
                 ("planar-faces", "the regions between the lines of a map"),
                 ("trapezoidal-map", "in which region a point lies, asked many times"),
                 ("manhattan-distance", "distances along streets")]))))

# ---- chance and uncertainty
DRAWING = ("Do you pick from things that you already have?",
    ("Should some of them come up more often than others?",
        [("alias-method", "many draws from the same list"),
         ("weighted-reservoir", "a few from a stream, once"),
         ("priority-sampling", "a sample from which you can estimate totals")],
        ("Do you know beforehand how many there are?",
            [("floyd-sampling", "a few out of many"),
             ("sattolo", "all of them, in random order")],
            [("reservoir-sampling", "a fair sample from a stream of unknown length")])),
    ("Is each draw a number or a point?",
        ("Should they be spread more evenly than chance would do it?",
            [("low-discrepancy", "for averages over an area"),
             ("poisson-disk", "for dots that keep their distance")],
            [("random-number-generators", "where random numbers come from"),
             ("ziggurat", "normally distributed numbers, fast"),
             ("knuth-yao", "exact chances from coin flips"),
             ("coloured-noise", "a random signal that changes slowly or quickly")]),
        [("metropolis-hastings", "anything whose chances you can only compare"),
         ("coupling-from-the-past", "the same, and exactly right"),
         ("wilson", "a random maze or spanning tree")]))

CHANCE = ("Do you want to draw something at random?",
    DRAWING,
    ("Do you have data, and want to know how sure you can be?",
        ("Is it about the prediction of a model?",
            [("conformal-prediction", "a range that is right nine times out of ten, for any model"),
             ("particle-filter", "where something is now, from rough measurements")],
            ("Do you look at the results while they are still coming in?",
                [("confidence-sequences", "look as often as you like"),
                 ("welford", "the mean and the spread so far")],
                [("bootstrap", "a range for any figure you can calculate"),
                 ("counting-intervals", "medians, shares, and things that never happened"),
                 ("monte-carlo", "how many samples you need"),
                 ("tail-bounds", "how unlikely a large deviation is")])),
        ("Do you have to decide again and again, or against an opponent?",
            [("multiplicative-weights", "whose advice to follow"),
             ("regret-matching", "games with hidden cards"),
             ("monte-carlo-tree-search", "board games, knowing only the rules"),
             ("online-matching", "take it or leave it, at once")],
            ("Should chance just help the computer to be faster or simpler?",
                [("simulated-annealing", "a good solution among far too many"),
                 ("moser-tardos", "one that breaks none of many rules"),
                 ("freivalds", "check a product without computing it"),
                 ("miller-rabin", "test huge numbers for primality"),
                 ("karger-min-cut", "a smallest cut in a few lines"),
                 ("power-of-two-choices", "spread work evenly")],
                [("pigeonhole", "when a repeat is certain, or likely"),
                 ("entropy", "how much there is to know at all"),
                 ("tail-bounds", "how far off chance will take you")]))))

# ---- keeping data and asking about it
STREAM = ("Do you want to know how often things occur?",
    ("Only the most frequent ones?",
        [("space-saving", "the top of the list, with a guaranteed error"),
         ("majority-vote", "whether one makes up more than half")],
        [("count-min", "any of them, never too low"),
         ("count-sketch", "any of them, right on average")]),
    ("Only whether you have seen something before?",
        [("bloom-filter", "the simplest, and things can be added"),
         ("quotient-filter", "things can be removed too"),
         ("xor-filter", "the smallest, for a set that stays as it is")],
        ("Do you want to know how many there are?",
            [("hyperloglog", "how many different ones"),
             ("morris-counter", "how many in all, in a few bits")],
            [("welford", "the mean and the spread"),
             ("t-digest", "the median and other percentiles"),
             ("reservoir-sampling", "a fair sample to look at later"),
             ("kahan-summation", "a total of many small numbers, without losing digits")])))

STORE = ("Is there too much to keep, so that a good estimate has to do?",
    STREAM,
    ("Do you look things up by their exact name or number?",
        ("Are they spread over several machines?",
            [("rendezvous-hashing", "which machine has it, even when machines come and go"),
             ("power-of-two-choices", "keep the load even")],
            [("cuckoo-hashing", "at most two looks per search"),
             ("perfect-hashing", "a fixed set of names, without any gaps"),
             ("bloomier-filter", "a value for each of a fixed set, without the names"),
             ("sparse-set", "small whole numbers, and cleared in no time")]),
        ("Is it a row of values, and you ask about stretches of it?",
            ("Do the values change in between?",
                [("fenwick-tree", "sums, in very little code"),
                 ("segment-tree", "sums, minima, and changes to whole stretches")],
                [("prefix-sums", "sums"),
                 ("wavelet-tree", "the median or any other rank"),
                 ("lowest-common-ancestor", "minima, with its sparse table"),
                 ("monotonic-queue", "the largest value in a window that moves along"),
                 ("mo-algorithm", "anything you can update one value at a time")]),
            ("Do you always need just the smallest or the most urgent?",
                [("binary-heap", "the usual choice"),
                 ("skew-heap", "when two piles are merged"),
                 ("timing-wheels", "millions of timers"),
                 ("li-chao-tree", "the lowest of many lines at a given place")],
                ("Do they have an order, and you ask for the next one or the tenth?",
                    [("binary-search", "nothing is ever added"),
                     ("avl-tree", "a sorted set that is never slow"),
                     ("treap", "one that can be split and joined"),
                     ("skip-list", "the same from linked lists"),
                     ("splay-tree", "the same few are asked for again and again"),
                     ("van-emde-boas", "whole numbers of limited size, very fast")],
                    ("Are you looking for what is similar, not equal?",
                        [("bk-tree", "words with a typo or two"),
                         ("kd-tree", "points nearby"),
                         ("minhash", "sets with much in common")],
                        [("union-find", "groups that are merged"),
                         ("partition-refinement", "groups that are split"),
                         ("interval-tree", "stretches of time that contain a moment"),
                         ("rope", "a long text that is edited"),
                         ("amortised-analysis", "why growing a list step by step is cheap")]))))))

# ---- text, messages and secrets
SECRETS = ("Should somebody calculate with data without seeing it?",
    ("Do several people each hold a part of it?",
        [("garbled-circuits", "any question about two people's data"),
         ("private-set-intersection", "what two lists have in common"),
         ("shamir-secret-sharing", "a secret that only several can open together")],
        [("paillier", "adding hidden numbers"),
         ("learning-with-errors", "adding them, safe from quantum computers"),
         ("gsw-homomorphic", "adding and multiplying, so anything at all")]),
    ("Do you want to prove something, such as who wrote it or that it is unchanged?",
        [("sha-256", "a short fingerprint of any file"),
         ("merkle-tree", "that one piece belongs to a large whole"),
         ("zero-knowledge", "a signature that anyone can check, or that you know a secret without telling it"),
         ("lamport-signatures", "a signature safe from quantum computers")],
        ("Do both sides already share a key?",
            [("chacha20", "then this makes the message unreadable")],
            [("diffie-hellman", "agree on a key in public"),
             ("x25519", "the same with short keys, as browsers do it"),
             ("rsa", "send something to the owner of a public key"),
             ("shamir-secret-sharing", "keep a key in several hands")])))

TEXT = ("Must somebody be kept from reading or changing it?",
    SECRETS,
    ("Does it travel between machines, or lie on several of them?",
        ("Can bits get lost or changed on the way?",
            [("hamming-codes", "single bits, as in memory"),
             ("reed-solomon", "whole bytes, as on a scratched disc")],
            [("raft", "all machines must agree on one order"),
             ("crdts", "everyone writes when they like, and it still fits together"),
             ("vector-clocks", "who knew what when they wrote")]),
        ("Should it become shorter?",
            [("lz77-deflate", "whole stretches occur again"),
             ("burrows-wheeler", "sort it first, so that equal letters meet"),
             ("huffman-coding", "short codes for frequent letters"),
             ("arithmetic-coding", "as short as possible, even fractions of a bit"),
             ("asymmetric-numeral-systems", "as short as that, and faster"),
             ("entropy", "how short it can get at all")],
            ("Are you looking for a given word or pattern?",
                ("May it contain mistakes?",
                    [("bitap", "short patterns, in a few machine words"),
                     ("myers-bit-parallel", "how many edits apart, very fast"),
                     ("bk-tree", "similar words in a dictionary")],
                    ("Will the same text be searched many times?",
                        [("suffix-array", "a sorted index, small and simple"),
                         ("suffix-automaton", "one that grows with the text"),
                         ("ukkonen", "the suffix tree, for harder questions")],
                        [("kmp", "one pattern, never looking back"),
                         ("z-algorithm", "the same, and easier to remember"),
                         ("aho-corasick", "many patterns at once"),
                         ("rabin-karp", "many patterns of the same length")])),
                ("Do you compare two texts?",
                    [("dynamic-programming", "the edits between them, as a table"),
                     ("hirschberg", "the same for long texts, in little memory"),
                     ("myers-bit-parallel", "only the number of edits, fast"),
                     ("suffix-automaton", "the longest piece that both contain")],
                    ("Are you looking for symmetry or repeats inside it?",
                        [("manacher", "the longest palindrome"),
                         ("eertree", "all different palindromes"),
                         ("main-lorentz", "pieces that are repeated at once"),
                         ("booth-rotation", "whether two rings of letters are the same"),
                         ("lyndon-factorization", "its smallest rotation and building blocks")],
                        [("expression-parsing", "what a formula means"),
                         ("predictive-text", "finish a word while it is typed"),
                         ("sliding-window", "the longest stretch with few different letters"),
                         ("rope", "edit a very long text"),
                         ("de-bruijn", "a text that contains every short word once")]))))))

# ---- calculating
WHOLE = ("Is it about primes or factors?",
    [("miller-rabin", "whether one huge number is prime"),
     ("pollard-rho", "what its factors are"),
     ("linear-sieve", "all primes up to a limit"),
     ("fermat-euler", "the theorem behind the tests")],
    ("Do only the remainders count, as on a clock?",
        ("Do you want to divide there, or take a root?",
            [("modular-inverse", "divide, once or many times"),
             ("extended-euclid", "divide when the clock's size isn't prime"),
             ("square-roots-mod-p", "take a square root")],
            [("binary-exponentiation", "raise to a huge power"),
             ("montgomery-multiplication", "multiply without dividing"),
             ("chinese-remainder", "put a number together from its remainders"),
             ("lucas-theorem", "binomial coefficients of huge numbers"),
             ("fermat-euler", "make a huge exponent small")]),
        ("Are the numbers very long?",
            [("karatsuba", "thousands of digits"),
             ("number-theoretic-transform", "millions of digits, exactly"),
             ("fft", "millions of digits, with rounding"),
             ("pi-spigot", "the digits of pi, one after another")],
            [("extended-euclid", "the largest common divisor, and whole solutions of ax + by = c"),
             ("stern-brocot", "the best fraction near a number"),
             ("pell-equation", "whole solutions with squares"),
             ("xor-basis", "what a set of numbers can be combined to with XOR"),
             ("berlekamp-massey", "the rule behind a sequence"),
             ("cycle-detection", "where a sequence starts to repeat")])))

REAL = ("Are you solving equations?",
    [("gauss-jordan", "all of them linear"),
     ("newtons-method", "any smooth one, from a good guess"),
     ("binary-search", "any one that changes its sign, for certain"),
     ("durand-kerner", "all roots of a polynomial"),
     ("runge-kutta", "one that says how something changes with time")],
    ("Are you looking for the smallest or the largest value?",
        [("ternary-search", "one variable and a single peak"),
         ("nelder-mead", "a few variables, without derivatives"),
         ("simplex", "everything is linear, with limits"),
         ("lp-duality", "a proof that it can't get any better")],
        ("Is it a signal, or do you multiply every entry by every other?",
            [("fft", "which frequencies it contains, and fast products of polynomials"),
             ("discrete-cosine-transform", "the same for sound and images"),
             ("haar-wavelet", "signals with jumps"),
             ("walsh-hadamard", "pairs combined with XOR"),
             ("subset-convolution", "pairs of sets")],
            [("gaussian-quadrature", "the area under a smooth curve"),
             ("monte-carlo", "an average over many variables"),
             ("kahan-summation", "a sum of many numbers, without losing digits"),
             ("fast-inverse-sqrt", "one over a square root, with a trick"),
             ("freivalds", "check a product of matrices"),
             ("welford", "the mean and the spread")])))

# ---- everything else: the best, how many, games, rules
BEST = ("Is it an order in which to do things?",
    [("greedy-exchange", "jobs on one machine"),
     ("johnson-scheduling", "jobs that go through two machines"),
     ("held-karp", "any order, for up to about twenty things")],
    ("Do you have a dynamic program already, and it is too slow?",
        [("convex-hull-trick", "each step takes the best of many lines"),
         ("li-chao-tree", "the same when lines and questions come in any order"),
         ("divide-and-conquer-dp", "cut a row into groups, and the best cut only moves right"),
         ("knuth-optimization", "the best way to split an interval"),
         ("monotonic-queue", "each step looks back only a limited way")],
        ("Is it a stretch of a row, or a rectangle in a grid?",
            [("maximum-subarray", "the stretch with the largest sum"),
             ("sliding-window", "the longest stretch that still obeys a rule"),
             ("patience-sorting", "the longest rising sequence, with gaps"),
             ("largest-rectangle", "the largest rectangle under a skyline"),
             ("histogram-method", "the largest rectangle in a grid")],
            [("dynamic-programming", "small answers build up the large one"),
             ("meet-in-the-middle", "try everything, but only half at a time"),
             ("three-partition", "divide numbers into three equal shares"),
             ("greedy-exchange", "whether you may simply take the best each time"),
             ("approximation-algorithms", "nearly the best, when the best takes too long")])))

REST = ("Do you want to count, list or number arrangements?",
    ("Only how many there are?",
        [("inclusion-exclusion", "those that break none of several rules"),
         ("catalan-numbers", "brackets, trees and paths that never cross"),
         ("partition-numbers", "ways to split a number into parts"),
         ("burnside", "when turned or mirrored ones count as the same"),
         ("broken-profile", "ways to fill a small grid")],
        [("next-permutation", "one after the other, in order"),
         ("permutation-rank", "the millionth one, directly"),
         ("gray-code", "with one change at a time"),
         ("de-bruijn", "all of them in one short row")]),
    ("Is it a game or a puzzle?",
        ("Do you play against somebody?",
            [("sprague-grundy", "the last to move wins"),
             ("retrograde-analysis", "few enough positions to solve them all"),
             ("monte-carlo-tree-search", "too many positions for that"),
             ("regret-matching", "the other side's cards are hidden")],
            [("dancing-links", "Sudoku, and everything that must fit exactly"),
             ("fifteen-puzzle", "whether it can be solved at all"),
             ("countdown", "reach a number from six others"),
             ("josephus", "who is left when every third one leaves"),
             ("xor-basis", "switches that change several lights at once")]),
        ("Are there rules that must all hold at once?",
            [("two-sat", "each rule names two things, and one of them must hold"),
             ("horn-sat", "each rule says: if these hold, that holds too"),
             ("dancing-links", "each thing must be covered exactly once"),
             ("moser-tardos", "each rule touches only a few others"),
             ("simplex", "the rules are linear and there is something to gain")],
            ("Do you want to know how fast something can be?",
                [("master-theorem", "it calls itself on smaller parts"),
                 ("amortised-analysis", "it is slow only now and then"),
                 ("entropy", "whether it could be any faster")],
                [("binary-search", "where a yes begins in a sorted row"),
                 ("floyd-rivest", "the tenth smallest, without sorting"),
                 ("counting-inversions", "how far a list is from being sorted"),
                 ("shapley-value", "what each member of a group has earned"),
                 ("pairwise-sums", "the numbers, when only their sums are known"),
                 ("pigeonhole", "why two of them must be the same")]))))

TREE = ("Is it about things that are joined, or that lie somewhere: a network, a map, shapes or a picture?",
    ("Are they joined to each other, like towns by roads or people by friendship?",
        NETWORK,
        ("Is it a picture, or something you want to draw?", PICTURES, SHAPES)),
    ("Does chance play a part, or are you not sure of your data?",
        CHANCE,
        ("Do you collect things and ask about them again and again?",
            STORE,
            ("Is it about text, a message or a secret?",
                TEXT,
                ("Do you calculate with numbers, equations or functions?",
                    ("Are they whole numbers?", WHOLE, REAL),
                    ("Are you looking for the best of many possibilities?", BEST, REST))))))

# ---- checks
titles = {s: t for s, t, _, _ in POSTS}
found, depths = set(), []


def check(node, depth):
    if isinstance(node, list):
        depths.append(depth)
        slugs = [s for s, _ in node]
        if not 1 <= len(node) <= 6 or len(set(slugs)) != len(slugs):
            sys.exit(f"finder.py: an answer must name one to six different posts: {slugs}")
        for s, why in node:
            if s not in titles:
                sys.exit(f"finder.py: unknown post {s}")
            if re.search(r"[$<&\\]", why) or why.endswith("."):
                sys.exit(f"finder.py: {s}: plain words only, and no full stop: {why}")
            found.add(s)
        return
    question, yes, no = node
    if not question.endswith("?") or re.search(r"[$<&\\]", question):
        sys.exit(f"finder.py: not a plain question: {question}")
    check(yes, depth + 1)
    check(no, depth + 1)


check(TREE, 0)
if found != set(titles):
    sys.exit(f"finder.py: no answer names {sorted(set(titles) - found)}")

# ---- the page
esc = lambda s: html.escape(s, quote=False)


def show(node, pad):
    if isinstance(node, list):
        items = "".join(f'\n{pad}<li><a href="{s}/index.html">{esc(titles[s])}</a>: {esc(why)}</li>' for s, why in node)
        return f'<ul class="answers">{items}</ul>'
    question, yes, no = node
    return (f'<details class="ask"><summary>{esc(question)}</summary>\n'
            f'{pad}<div class="yes"><b>Yes</b>\n{pad}{show(yes, pad + " ")}</div>\n'
            f'{pad}<div class="no"><b>No</b>\n{pad}{show(no, pad + " ")}</div></details>')


body = f"""<h1>Which Algorithm?</h1>
        <p>You have a problem and don't know what it is called. Answer a few questions with yes or no, and the page names the posts that fit. If neither answer seems right, take the closer one: many posts can be reached in more than one way.</p>
        <div id="finder"></div>
        <details class="whole-tree"><summary>All the questions at once</summary>
{show(TREE, " ")}
        </details>"""
state = write_page("find.html", "Which Algorithm?", body, ["find.js"], maths=False)
print(f"find.html: {len(depths)} answers, {sum(depths) / len(depths):.1f} questions on average and at most {max(depths)}{state}")
