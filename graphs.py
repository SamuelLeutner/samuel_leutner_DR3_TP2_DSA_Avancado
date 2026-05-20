class GraphAdjList:
    def __init__(self):
        self.adj = {}

    def add_vertex(self, v):
        if v not in self.adj:
            self.adj[v] = set()

    def add_edge(self, u, v, directed=False):
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u].add(v)
        if not directed:
            self.adj[v].add(u)

    def has_edge(self, u, v):
        return v in self.adj.get(u, set())

    def to_mermaid(self, directed=False) -> str:
        lines = ["graph TD" if directed else "graph LR"]
        seen_edges = set()
        for u, neighbors in self.adj.items():
            for v in neighbors:
                if not directed:
                    edge = tuple(sorted([u, v]))
                    if edge in seen_edges:
                        continue
                    seen_edges.add(edge)
                    lines.append(f"    {u} --- {v}")
                else:
                    lines.append(f"    {u} --> {v}")
        return "\n".join(lines)


class GraphAdjMatrix:
    def __init__(self):
        self.index = {}
        self.mat = []

    def add_vertex(self, v):
        if v not in self.index:
            idx = len(self.index)
            self.index[v] = idx
            for row in self.mat:
                row.append(0)
            self.mat.append([0] * (idx + 1))

    def add_edge(self, u, v, directed=False):
        self.add_vertex(u)
        self.add_vertex(v)
        i, j = self.index[u], self.index[v]
        self.mat[i][j] = 1
        if not directed:
            self.mat[j][i] = 1

    def has_edge(self, u, v):
        if u in self.index and v in self.index:
            return self.mat[self.index[u]][self.index[v]] == 1
        return False
