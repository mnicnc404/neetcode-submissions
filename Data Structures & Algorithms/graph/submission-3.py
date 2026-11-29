class Graph:
    
    def __init__(self):
        self.adj = {}

    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.adj:
            self.adj[src] = set()
        if dst not in self.adj:
            self.adj[dst] = set()
        self.adj[src].add(dst)

    def removeEdge(self, src: int, dst: int) -> bool:
        if src not in self.adj or dst not in self.adj[src]:
            return False
        self.adj[src].remove(dst)
        return True

    # def dfs_visit(self, src, dst, visited):
    #     if src == dst:
    #         return True
    #     visited.add(src)
    #     for neighbor in self.adj.get(src, set()):
    #         if neighbor not in visited:
    #             if self.dfs_visit(neighbor, dst, visited):
    #                 return True
    #     return False

    def hasPath(self, src: int, dst: int) -> bool:
        visited = set()
        # return self.dfs_visit(src, dst, visited)
        queue = deque([src])
        while queue:
            curr = queue.popleft()
            if curr == dst:
                return True
            visited.add(curr)
            for neighbor in self.adj.get(curr, set()):
                if neighbor not in visited:
                    queue.append(neighbor)
        return False


