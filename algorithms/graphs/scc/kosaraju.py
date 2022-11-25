def kosaraju(graph):
    """
    Finds Strongly Connected Components in a directional graph in O(|V| + |E|) time.
    >>> kosaraju([[1], [2], [0], [1, 2, 4], [3, 5], [2, 6], [5], [4, 6]])
    [[0, 2, 1], [5, 6], [3, 4], [7]]
    """

    def reverse(graph):
        res = [[] for _ in graph]
        for i, _ in enumerate(graph):
            for v in graph[i]:
                res[v].append(i)
        return res

    def dfs(graph, nodes, order, scc):
        times_seen = [-1] * len(graph)
        for start in nodes:
            if times_seen[start] == -1:
                times_seen[start] = 0
                scc.append([start])
                to_visit = [start]
                while to_visit:
                    current = to_visit[-1]
                    children = graph[current]
                    if times_seen[current] == len(children):
                        to_visit.pop()
                        order.append(current)
                    else:
                        child = children[times_seen[current]]
                        times_seen[current] += 1
                        if times_seen[child] == -1:
                            times_seen[child] = 0
                            to_visit.append(child)
                            scc[-1].append(child)

    n = len(graph)
    order = []
    dfs(graph, range(n), order, [])
    scc = []
    dfs(reverse(graph), order[::-1], [], scc)
    return scc[::-1]
