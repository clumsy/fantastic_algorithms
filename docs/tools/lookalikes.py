"""Write lookalikes.html: pairs of algorithms that are easily mixed up, with the one difference that decides between them.

GROUPS below is the source: (heading, [pair, ...]), a pair being a dict with
  a, b        the two posts, and an, bn their short names in the heading "an or bn?"
  same        what they share, which is why they get mixed up
  diff        the one difference, as a line to remember
  ta, tb      when to take the one or the other
  case, pick  a small case to try, and the answer, hidden until clicked
Maths is $TeX$. sections.py links each of these posts to its pairs under Check Yourself.
"""
import html
import os
import re
import sys

TOOLS = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, TOOLS)


def pair(a, an, b, bn, same, diff, ta, tb, case, pick):
    return dict(a=a, an=an, b=b, bn=bn, same=same, diff=diff, ta=ta, tb=tb, case=case, pick=pick)


GROUPS = [
("Networks", [
    pair("dijkstra", "Dijkstra", "minimum-spanning-tree", "Prim",
         "Both grow a tree from one place and always add the closest place outside it. The two loops differ in a single number.",
         "Dijkstra measures from the start, Prim from the nearest place already in the tree.",
         "You want the shortest way from one place to all others.",
         "You want to connect all places with as little cable as possible, whatever the way from one to another.",
         "Three towns: $s$ and $a$ are $2$ apart, $a$ and $b$ are $2$ apart, and $s$ and $b$ are $3$ apart. Which roads does each of them take, starting at $s$?",
         "Both begin with $s$ to $a$. Then Prim takes $a$ to $b$, because $2$ is less than $3$: $4$ in all, but from $s$ to $b$ it is $4$ as well. Dijkstra takes the direct road from $s$ to $b$, because $3$ is less than $2 + 2$. That makes $5$ in all, and $b$ is only $3$ away."),
    pair("dijkstra", "Dijkstra", "bellman-ford", "Bellman-Ford",
         "Both find the shortest ways from one place to all others, by improving a guess until nothing gets better.",
         "Dijkstra calls a place finished and never looks back. Bellman-Ford never calls anything finished.",
         "No step has a negative cost. It is much faster.",
         "Some steps have a negative cost, or you want to know whether going round in a circle pays.",
         "From $s$ it costs $2$ to $a$ and $3$ to $b$, and from $b$ to $a$ it costs $-2$. How far is it to $a$?",
         "$1$, by way of $b$. Dijkstra finishes $a$ at $2$, before it has looked at $b$, and gets it wrong. Bellman-Ford corrects it."),
    pair("dijkstra", "Dijkstra", "a-star", "A*",
         "Both always continue from the most promising place, and both find the shortest way.",
         "A* also counts what is still to come. With no idea of that, it is Dijkstra.",
         "You want the way to every place, or you have no idea how far the goal is.",
         "You have one goal and an estimate that is never too high, such as the straight line on a map.",
         "You are planning a drive from Munich to Hamburg. Which one looks at roads in Austria?",
         "Dijkstra. Salzburg is closer to Munich than Hamburg is, so it comes first. A* sees that every road there leads away from the goal, and leaves most of them alone."),
    pair("tarjan-scc", "Strong components", "biconnected-components", "Biconnected components",
         "Both are by Tarjan's method: one depth-first search and one number per place, how far back it can climb.",
         "Strong components are about one-way links, bridges and biconnected components about links that may break.",
         "Links have a direction, and you ask who can get to whom and back.",
         "Links work both ways, and you ask which single failure would split the network.",
         "Which one finds the streets that a town must not close, if everyone still has to get everywhere on foot?",
         "The biconnected components, or rather the bridges that come with them. On foot, every street works in both directions."),
    pair("minimum-spanning-tree", "Spanning tree", "directed-mst", "Spanning arborescence",
         "Both connect everything as cheaply as possible, without a single link too many.",
         "With one-way links, the cheapest link into a place may come from the wrong side.",
         "Links work in both directions. Taking the cheapest one is then always safe.",
         "Links go one way, and everything must be reached from one place.",
         "The link between $r$ and $b$ costs $1$, but runs only from $b$ to $r$. Can you use it to reach $b$ from $r$?",
         "No. Kruskal would take it first and be content. The directed algorithm asks for each place what the cheapest link <em>into</em> it is."),
    pair("dinic", "Dinic", "push-relabel", "Push-relabel",
         "Both find the largest flow from one place to another, and with it the smallest cut.",
         "Dinic sends whole paths from start to end. Push-relabel floods the network and lets every place pass on what it has too much of.",
         "The usual choice, and very fast when every link carries just one unit, as in matching.",
         "The network is dense, with links between most pairs.",
         "You stop both halfway. Which one already shows a flow that you could use?",
         "Dinic. Everything it has sent has arrived. In push-relabel, some places still hold more than they have passed on."),
    pair("karger-min-cut", "Karger", "stoer-wagner", "Stoer-Wagner",
         "Both look for the lightest cut of the whole network by merging places until two are left.",
         "Karger merges at random and has to try again and again. Stoer-Wagner merges in a fixed order and is right the first time.",
         "You want the shortest program, or all the smallest cuts.",
         "You want the answer for certain, on a network of moderate size.",
         "One run of each has ended with a cut of $5$ links. Do you know the answer?",
         "From Stoer-Wagner, yes. From Karger you know only that the smallest cut has at most $5$ links."),
    pair("gale-shapley", "Stable matching", "hungarian", "Hungarian",
         "Both pair two sides, such as people and jobs, so that the result is the best in some sense.",
         "A stable matching leaves no two who would rather have each other. The Hungarian algorithm makes the total as large as possible, whatever anyone wants.",
         "Everyone decides for themselves and could walk away.",
         "One person decides for all, and only the total counts.",
         "$A$ is worth $10$ in job $X$ and $9$ in $Y$, and $B$ is worth $9$ in $X$ and $1$ in $Y$. Everyone prefers the larger number. What do the two choose?",
         "The stable matching gives $X$ to $A$, since both want that most, and leaves $Y$ for $B$: $11$ in all. The Hungarian algorithm swaps them and gets $18$."),
]),
("Keeping data", [
    pair("prefix-sums", "Prefix sums", "fenwick-tree", "Fenwick tree",
         "Both give the sum of any stretch as the difference of two totals.",
         "Prefix sums are for data that stays as it is. A Fenwick tree is for data that changes.",
         "The values are fixed. A sum is one subtraction.",
         "Values change between the questions. Changing and asking both take about $\\log_2 n$ steps.",
         "A shop asks for the sales between two days, once a minute, and corrects an old day once a year. What do you take?",
         "Prefix sums. Once a year you add up everything again, and that costs less than making every question slower."),
    pair("fenwick-tree", "Fenwick tree", "segment-tree", "Segment tree",
         "Both answer questions about stretches of a row whose values change, in about $\\log_2 n$ steps.",
         "A Fenwick tree has to subtract. A segment tree only has to combine.",
         "Sums, or anything else that can be undone. It is one array and a few lines.",
         "Minimum, maximum, or changing a whole stretch at once.",
         "You want the largest value between places $3$ and $7$, and the values change. Which one?",
         "The segment tree. From the largest value of the first seven you can't take away the first two."),
    pair("segment-tree", "Segment tree", "interval-tree", "Interval tree",
         "Both are trees over a line, and both names are about stretches of it.",
         "In a segment tree you ask about a stretch of values. In an interval tree the stretches themselves are the data.",
         "You have a row of numbers and want the sum or the largest from here to there.",
         "You have many stretches, such as appointments, and want all that contain a given moment.",
         "Which meetings are going on at $11$ o'clock?",
         "The interval tree. The meetings are stored, each with its beginning and its end."),
    pair("avl-tree", "AVL tree", "treap", "Treap",
         "Both keep a sorted set in a tree that stays short, so that searching is fast.",
         "An AVL tree is balanced by a rule, a treap by chance.",
         "No single search may be slow, not even with bad luck.",
         "You want to cut the set in two and join it again, or write as little code as possible.",
         "Somebody adds the numbers from $1$ to $100{,}000$ in order. Which of the two turns into a long chain?",
         "Neither. The AVL tree turns itself back after each one. The treap doesn't care about the order, because its shape depends only on the random priorities."),
    pair("bloom-filter", "Bloom filter", "xor-filter", "Xor filter",
         "Both say \"certainly not\" or \"probably\" in a few bits per entry, and are never wrong about \"certainly not\".",
         "A Bloom filter can take in new entries at any time. An xor filter is built once and is smaller.",
         "Entries keep arriving.",
         "The list is finished before you begin. It needs about $15\\%$ less space, and each question reads just three places.",
         "A browser gets a list of dangerous addresses once a day. Which one?",
         "The xor filter. A new list means a new filter, and nothing is added in between."),
]),
("Text", [
    pair("kmp", "KMP", "z-algorithm", "Z-algorithm",
         "Both find a word in a text in one pass, by first comparing the word with its own beginning.",
         "KMP asks at each place how much of the beginning <em>ends</em> here. The Z-algorithm asks how much of it <em>starts</em> here.",
         "The text comes letter by letter and you can't go back.",
         "The whole text is there. Many find it easier to write from memory.",
         "The word is <code>aabaaab</code>. What do the two say about the fifth letter?",
         "KMP says $2$: <code>aa</code> ends there, and the word begins with it. The Z-algorithm says $3$: <code>aab</code> starts there, and the word begins with that too."),
    pair("suffix-array", "Suffix array", "suffix-automaton", "Suffix automaton",
         "Both prepare a text so that any word can be found in it without reading the text again.",
         "The array sorts the endings of a finished text. The automaton grows with every letter.",
         "The text is fixed. It is one list of numbers, and small.",
         "The text keeps growing, or you ask how many different pieces it has.",
         "You have a whole genome, and it won't change. Which one?",
         "The suffix array. One number per letter is a great advantage when there are three thousand million of them."),
    pair("huffman-coding", "Huffman", "arithmetic-coding", "Arithmetic coding",
         "Both give frequent symbols less room than rare ones.",
         "Huffman pays in whole bits. Arithmetic coding also pays in fractions of a bit.",
         "No symbol is very frequent, and reading should be as simple as possible.",
         "One symbol is far more frequent than the others, or the frequencies change on the way.",
         "A sensor says \"all is well\" $95$ times out of $100$. How long do $1{,}000$ reports become?",
         "With Huffman $1{,}000$ bits, because no report can be shorter than one. With arithmetic coding about $290$."),
]),
("Streams and chance", [
    pair("reservoir-sampling", "Reservoir sampling", "floyd-sampling", "Floyd's sampling",
         "Both pick $k$ things out of many, so that each selection is equally likely.",
         "The reservoir doesn't need to know how many there are. Floyd needs to know, and then looks only at the $k$ it takes.",
         "They come one after another, and nobody knows when it ends.",
         "You know how many there are, and can reach each of them directly.",
         "Ten random pages out of a book with $800$?",
         "Floyd's. Ten random numbers and you are done. The reservoir would turn over all $800$ pages."),
    pair("count-min", "Count-Min", "count-sketch", "Count Sketch",
         "Both estimate how often something occurred from a small table of counters, with the same few hash functions.",
         "Count-Min only ever adds, so it is never too low. Count Sketch adds and subtracts, so its errors cancel on average.",
         "Too high is harmless, but too low is not.",
         "The estimate should be right on average and not always a little too high, or things are also taken back.",
         "Somebody may send $100$ messages a day, and you want to stop everyone who sends more. Which one never lets anybody slip through?",
         "Count-Min. It never counts too few. In rare cases it stops somebody who has sent less."),
    pair("majority-vote", "Misra-Gries", "space-saving", "Space-Saving",
         "Both find the most frequent things with only $k$ counters.",
         "When all counters are taken, Misra-Gries lowers them all. Space-Saving gives the smallest one to the newcomer.",
         "You want counts that are never too high.",
         "You want counts that are never too low, and a list of the top ten.",
         "There are two counters, and <code>a a b a c</code> comes along. What do they show at the end?",
         "Misra-Gries: $a$ has $2$, although it came three times. Space-Saving: $a$ has $3$ and $c$ has $2$, although $c$ came only once."),
    pair("monte-carlo", "Monte Carlo", "low-discrepancy", "Low-discrepancy points",
         "Both estimate an average by trying many points.",
         "Random points leave gaps and form clumps. Low-discrepancy points fill the gaps on purpose.",
         "There are very many variables, or you want to know how large the error may be.",
         "There are few variables and the function is smooth. The error falls almost like $1/n$ and not like $1/\\sqrt n$.",
         "You need one more correct digit. How many more points does that take?",
         "A hundred times as many random ones, but only a little more than ten times as many of the others."),
    pair("bootstrap", "Bootstrap", "conformal-prediction", "Conformal prediction",
         "Both turn data into a range, without assuming anything about its distribution.",
         "The bootstrap gives a range for a figure about all of them. Conformal prediction gives one for the next single case.",
         "How far off could this median be?",
         "Between which values will the next one lie?",
         "You know how long $1{,}000$ people waited. Which range is wider, that for the average or that for the next person?",
         "The one for the next person. With more data the average gets more and more certain, but people stay as different as they are."),
]),
("The best of many", [
    pair("greedy-exchange", "Greedy", "dynamic-programming", "Dynamic programming",
         "Both put a solution together step by step.",
         "Greedy decides once and never looks back. Dynamic programming keeps the best result for every situation it could still need.",
         "You can show that swapping towards the greedy choice never makes things worse.",
         "A choice that looks good now can hurt later.",
         "Pay $6$ with coins of $1$, $3$ and $4$, using as few as possible.",
         "Greedy takes $4 + 1 + 1$, three coins. Dynamic programming finds $3 + 3$."),
    pair("convex-hull-trick", "Convex hull trick", "li-chao-tree", "Li Chao tree",
         "Both keep many straight lines and say which one is the lowest at a given place.",
         "The convex hull trick wants the lines sorted by slope. The Li Chao tree takes them in any order.",
         "The slopes only rise or only fall, as in many dynamic programs. It is a simple stack.",
         "Lines come in any order, or hold only on a part of the range.",
         "The slopes arrive as $3$, $-1$, $5$. Which one?",
         "The Li Chao tree. The $5$ would belong at one end of the list and the $-1$ at the other."),
    pair("divide-and-conquer-dp", "Divide and conquer DP", "knuth-optimization", "Knuth's optimisation",
         "Both speed up a dynamic program by knowing that the best cut moves only one way.",
         "The first cuts a row into $k$ groups. The second keeps splitting an interval in two.",
         "The row is cut into groups that stand one after another.",
         "The result for a stretch comes from the best split into two smaller stretches.",
         "Stones lie in a row, and you may only merge neighbours. In which order is it cheapest?",
         "Knuth's. The last merge splits the row into a left and a right part, and each of them is the same problem again."),
    pair("sliding-window", "Sliding window", "monotonic-queue", "Monotonic queue",
         "In both, two ends move to the right and never back.",
         "A sliding window looks for the best stretch. A monotonic queue knows the largest value in a stretch whose length is given.",
         "The question is how long the stretch may be.",
         "The length is fixed, and you want the maximum or minimum inside.",
         "<code>abaccab</code>: how long is the longest stretch with at most two different letters?",
         "$4$, <code>acca</code>. The length is what you are looking for, so it is a case for the sliding window."),
]),
("Numbers, codes and machines", [
    pair("binary-search", "Bisection", "newtons-method", "Newton",
         "Both close in on the place where a function is zero.",
         "Bisection asks only for the sign and always arrives. Newton also uses the slope, and is much faster if you start close enough.",
         "You know two places with different signs, and nothing may go wrong.",
         "You have a good guess and can calculate the slope.",
         "The square root of $2$ to twelve digits. How many steps does each of them take?",
         "Bisection about $40$, starting from $1$ and $2$. Newton $3$, starting from $1.5$."),
    pair("fft", "FFT", "number-theoretic-transform", "NTT",
         "It is the same algorithm. Only the circle is different on which it calculates.",
         "The FFT calculates with complex numbers and rounds. The NTT calculates with remainders and is exact.",
         "Sound, images and measurements, where the last digit doesn't matter.",
         "Whole numbers, where every digit must be right.",
         "Which frequencies are in this recording?",
         "The FFT. The numbers of the NTT are exact, but they don't stand for any frequency."),
    pair("hamming-codes", "Hamming", "reed-solomon", "Reed-Solomon",
         "Both add a little extra so that mistakes can be found and put right.",
         "Hamming repairs one bit. Reed-Solomon repairs whole bytes.",
         "Mistakes are rare and come alone, as in memory.",
         "Mistakes come in groups, such as a scratch on a disc.",
         "Eight bits in a row are wrong. What happens?",
         "A Hamming code can't repair that. For Reed-Solomon it is one wrong byte, or two if it lies across a border."),
    pair("diffie-hellman", "Diffie-Hellman", "rsa", "RSA",
         "Both are about secrets between people who have never met, and both raise numbers to powers.",
         "With Diffie-Hellman both sides make a new secret together. With RSA one side sends something that only the other can open.",
         "Two sides are talking right now and need a key.",
         "You want to sign something, or send a secret to someone who isn't there at the moment.",
         "Somebody steals your private RSA key next year. Can they read what was sent to you today?",
         "Yes, everything that was encrypted for this key. With Diffie-Hellman and a new secret every time, the old secrets have long been thrown away."),
    pair("raft", "Raft", "crdts", "CRDT",
         "Both keep the same data on several machines.",
         "Raft makes sure there is one order for everything. CRDTs make sure the order doesn't matter.",
         "There must be only one answer, for example who got the last seat.",
         "Everyone should be able to go on working, even without a connection.",
         "The connection breaks, with two machines on one side and three on the other. Who can still write?",
         "With Raft only the three. With CRDTs everyone, and later it all fits together again."),
]),
]
PAIRS = [p for _, pairs in GROUPS for p in pairs]


def anchor(p):
    return re.sub(r"[^a-z0-9]+", "-", f'{p["an"]} or {p["bn"]}'.lower().replace("*", " star")).strip("-")


def links(slug):
    """the pairs a post is in: (name of the other one, address on the page)"""
    return [((p["bn"] if p["a"] == slug else p["an"]), "lookalikes.html#" + anchor(p)) for p in PAIRS if slug in (p["a"], p["b"])]


def main():
    from posts import POSTS
    from sitepage import write_page
    titles = {s: t for s, t, _, _ in POSTS}
    seen = set()
    for p in PAIRS:
        for s in (p["a"], p["b"]):
            if s not in titles:
                sys.exit(f"lookalikes.py: unknown post {s}")
        if frozenset((p["a"], p["b"])) in seen or anchor(p) in seen:
            sys.exit(f"lookalikes.py: {p['a']} and {p['b']} are listed twice")
        seen |= {frozenset((p["a"], p["b"])), anchor(p)}
        for k, v in p.items():
            text = re.sub(r"</?(em|code)>", "", v)
            if v.count("$") % 2 or text != html.escape(text, quote=False):
                sys.exit(f"lookalikes.py: {p['a']} and {p['b']}: {k} has an odd $ or a stray < or &: {v}")
    out, menu = [], []
    for heading, pairs in GROUPS:
        menu.append(f'<li>{heading}: ' + ", ".join(f'<a href="#{anchor(p)}">{p["an"]} or {p["bn"]}</a>' for p in pairs) + '</li>')
        out.append(f'<h2>{heading}</h2>')
        for p in pairs:
            card = lambda s, name, when: f'<div><p class="name">Take <a href="{s}/index.html">{name}</a></p><p>{when}</p></div>'
            out.append(f'<h3 id="{anchor(p)}">{p["an"]} or {p["bn"]}?</h3>\n<p>{p["same"]}</p>\n<p class="remember">{p["diff"]}</p>\n'
                       f'<div class="either">{card(p["a"], p["an"], p["ta"])}{card(p["b"], p["bn"], p["tb"])}</div>\n'
                       f'<details class="recall"><summary>{p["case"]}</summary>\n<p>{p["pick"]}</p></details>')
    body = f"""<h1>Look-Alikes</h1>
        <p>Some algorithms are easy to mix up, because they look the same or answer nearly the same question. For each pair there is one difference that decides which you need, when to take which, and a small case to try before you open the answer.</p>
        <ul class="either-menu">{"".join(menu)}</ul>
{chr(10).join(out)}"""
    state = write_page("lookalikes.html", "Look-Alikes", body)
    print(f"lookalikes.html: {len(PAIRS)} pairs{state}")


if __name__ == "__main__":
    main()
