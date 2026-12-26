"""What each post's algorithm is used for: the "Where to Use It" section of every post (sections.py) and the questions of
the quiz (quiz.py) come from the files in uses/. A post there is its slug on a line, then one use per line:

  problem :: how the algorithm solves it :: also other-post another-post

The problem completes "How do you ...?", so it starts with a verb and has no full stop. It describes the task without the
words of the post's title, which would give the answer away (tests/quiz.js checks this), and gives sizes as numbers that a
reader can picture, "a list of a million" and not "n". The last part names the posts that solve it as well, and is left out
when there are none: the quiz accepts them, says that they work too, and never offers one of them as a wrong answer.
Maths is $TeX$.
"""
import glob
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS)
from posts import POSTS    # noqa: E402

# other names a reader may type for a post in the quiz and on the reading paths; its title and address are searched anyway
NAMES = {
    "aho-corasick": "multiple pattern matching automaton", "approximation-algorithms": "greedy", "auction-algorithm": "assignment",
    "avl-tree": "balanced binary search tree bst", "bfs-dfs": "topological sort", "biconnected-components": "articulation points cut vertices",
    "binary-exponentiation": "fast power matrix exponentiation", "binary-heap": "priority queue heapsort", "binary-search": "bisection",
    "bitap": "shift-and shift-or fuzzy", "bootstrap": "resampling", "bron-kerbosch": "clique", "burnside": "polya",
    "chinese-remainder": "crt garner", "closest-pair": "nearest", "convex-hull": "graham andrew", "convex-hull-trick": "cht",
    "count-min": "cms", "cycle-detection": "tortoise and hare", "dancing-links": "dlx exact cover algorithm x", "delaunay": "voronoi",
    "dinic": "max flow min cut", "directed-mst": "edmonds arborescence", "discrete-cosine-transform": "dct jpeg", "diffie-hellman": "dh key exchange",
    "dot-and-cross": "orientation", "dynamic-programming": "dp knapsack lcs coin change", "expression-parsing": "parser precedence",
    "extended-euclid": "gcd bezout", "fast-inverse-sqrt": "quake", "fenwick-tree": "bit binary indexed tree", "fft": "fourier convolution",
    "floyd-rivest": "quickselect", "gauss-jordan": "linear equations gaussian elimination", "gsw-homomorphic": "fhe homomorphic encryption",
    "heavy-light": "hld", "held-karp": "tsp travelling salesman", "hungarian": "assignment kuhn munkres", "hyperloglog": "hll distinct count",
    "johnson-lindenstrauss": "jl dimension reduction", "karatsuba": "big number multiplication", "kd-tree": "nearest neighbour knn",
    "kmp": "prefix function failure", "learning-with-errors": "lwe lattice kyber ml-kem", "link-cut-tree": "dynamic trees lct",
    "linear-sieve": "eratosthenes primes", "lowest-common-ancestor": "lca binary lifting", "low-discrepancy": "quasi monte carlo halton sobol",
    "lp-duality": "linear programming dual", "majority-vote": "boyer moore", "maximum-subarray": "kadane", "merkle-tree": "hash tree",
    "metropolis-hastings": "mcmc", "min-cost-flow": "mcmf", "minimum-spanning-tree": "mst", "minhash": "jaccard locality sensitive hashing",
    "monotonic-queue": "sliding window maximum deque", "monte-carlo-tree-search": "mcts uct", "modular-inverse": "modulo inverse division",
    "number-theoretic-transform": "ntt", "patience-sorting": "lis longest increasing subsequence", "poisson-disk": "blue noise",
    "prefix-sums": "cumulative summed area table integral image", "predictive-text": "trie autocomplete t9", "random-number-generators": "prng rng",
    "raft": "consensus replication", "rendezvous-hashing": "consistent hashing hrw", "sattolo": "shuffle", "segment-tree": "range update lazy",
    "sha-256": "hash hmac", "simplex": "linear programming lp", "sprague-grundy": "nim grundy game", "square-roots-mod-p": "tonelli shanks cipolla",
    "suffix-array": "lcp kasai", "suffix-automaton": "dawg sam", "tarjan-scc": "scc strongly connected", "timing-wheels": "timers",
    "two-sat": "2sat", "ukkonen": "suffix tree", "union-find": "dsu disjoint set", "van-emde-boas": "veb", "walsh-hadamard": "fwht xor convolution",
    "welford": "running variance", "x25519": "ecdh elliptic curve", "xor-basis": "linear basis", "zero-knowledge": "zkp schnorr",
    "bloom-filter": "membership", "cuckoo-hashing": "hash table", "treap": "balanced search tree", "largest-rectangle": "monotonic stack",
    "tail-bounds": "chernoff hoeffding", "entropy": "shannon kl", "k-means": "clustering lloyd", "newtons-method": "newton raphson",
}

order = [s for s, *_ in POSTS]


def load():
    """{post: [(problem, how, [posts that are right too]), ...]} in the order of posts.py"""
    out, where = {}, {}
    known = set(order)
    for path in sorted(glob.glob(os.path.join(TOOLS, "uses", "*.txt"))):
        name, post = os.path.basename(path), None
        for n, line in enumerate(open(path), 1):
            bad = lambda why: sys.exit(f"uses/{name}:{n}: {why}: {line.strip()[:90]}")
            if not line.strip():
                post = None
            elif not line.startswith("  "):
                post = line.strip()
                if post not in known or post in out:
                    bad("unknown post, or one that is listed twice")
                out[post] = []
            else:
                part = [p.strip() for p in line.split(" :: ")]
                if post is None or len(part) not in (2, 3):
                    bad("expected  problem :: how :: also ...  under a post")
                problem, how = part[:2]
                if problem[0] != problem[0].lower() or problem[-1] in ".?!:" or not re.search(r'[.?!]"?$', how):
                    bad("the problem starts small and has no full stop, the explanation has one")
                if re.search(r"\\sqrt|\\log|O\(", problem):
                    bad("give the size as a number, not as a formula")
                if problem in where:
                    bad(f"also a use of {where[problem]}")
                where[problem] = post
                also = part[2].split() if len(part) == 3 else ["also"]
                if also[0] != "also" or len(part) == 3 and len(also) < 2 or not set(also[1:]) <= known - {post}:
                    bad("the last part is also and other posts")
                out[post].append((problem, how, also[1:]))
    few = [s for s in order if len(out.get(s, [])) < 4]
    if few:
        sys.exit(f"uses: fewer than four uses for {few}")
    lost = sorted(set(NAMES) - known)
    if lost:
        sys.exit(f"uses.py: unknown posts {lost}")
    return {s: out[s] for s in order}


USES = load()
