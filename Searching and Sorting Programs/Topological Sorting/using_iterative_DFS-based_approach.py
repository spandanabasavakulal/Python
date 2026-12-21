from collections import defaultdict

class Graph:
    def __init__(self, vertices):
        self.graph = defaultdict(list)
        self.V = vertices

    def addEdge(self, u, v):
        self.graph[u].append(v)

    def topologicalSort(self):
        visited = [False] * self.V
        stack = []
        working_stack = []

        for i in range(self.V):
            if not visited[i]:
                working_stack.append((i, iter(self.graph[i])))
                while working_stack:
                    v, gen = working_stack[-1]
                    visited[v] = True
                    try:
                        next_v = next(gen)
                        if not visited[next_v]:
                            working_stack.append((next_v, iter(self.graph[next_v])))
                    except StopIteration:
                        working_stack.pop()
                        stack.insert(0, v)

        print(stack)

g = Graph(6)
g.addEdge(5, 2)
g.addEdge(5, 0)
g.addEdge(4, 0)
g.addEdge(4, 1)
g.addEdge(2, 3)
g.addEdge(3, 1)

print("Topological Sort using Iterative DFS:")
g.topologicalSort()