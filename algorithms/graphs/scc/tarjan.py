def tarjan(graph):
    """
    Finds Strongly Connected Components in a directional graph in O(|V| + |E|) time.
    >>> tarjan([[1], [2], [0], [1, 2, 4], [3, 5], [2, 6], [5], [4, 6]])
    [[2, 1, 0], [6, 5], [4, 3], [7]]
    """
    n = len(graph)
    dfs_num, dfs_min, dfs_time = [None] * n, [n] * n, 0
    waiting, waits = [], [False] * n
    times_seen = [-1] * n
    scc = []
    for start in range(n):
        if times_seen[start] == -1:
            times_seen[start] = 0
            to_visit = [start]
            while to_visit:
                current = to_visit[-1]
                if times_seen[current] == 0:
                    dfs_num[current] = dfs_min[current] = dfs_time
                    dfs_time += 1
                    waiting.append(current)
                    waits[current] = True
                children = graph[current]
                if times_seen[current] == len(children):
                    to_visit.pop()
                    dfs_min[current] = dfs_num[current]
                    for child in children:
                        if waits[child]:
                            dfs_min[current] = min(
                                dfs_min[current], dfs_min[child]
                            )
                    if dfs_min[current] == dfs_num[current]:
                        component = []
                        while True:
                            component.append(waiting.pop())
                            waits[component[-1]] = False
                            if component[-1] == current:
                                break
                        scc.append(component)
                else:
                    child = children[times_seen[current]]
                    times_seen[current] += 1
                    if times_seen[child] == -1:
                        times_seen[child] = 0
                        to_visit.append(child)
    return scc
