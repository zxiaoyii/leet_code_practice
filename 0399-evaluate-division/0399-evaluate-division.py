from collections import defaultdict, deque

class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph = defaultdict(dict)
        for (a, b), k in zip(equations, values):
            graph[a][b] = k
            graph[b][a] = 1 / k

        def bfs(x, y):
            if x not in graph or y not in graph:
                return -1.0
            queue = deque([(x, 1.0)])
            visited = {x}
            while queue:
                node, prod = queue.popleft()
                if node == y:
                    return prod
                for nxt, w in graph[node].items():
                    if nxt not in visited:
                        visited.add(nxt)
                        queue.append((nxt, prod * w))
            return -1.0
        return [bfs(x, y) for x, y in queries]
                    