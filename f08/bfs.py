# Breadth first search
#
# Runtime: O(V + E)


def bfs(G, v):
    if v not in G.vertexes:
        return "Node not in graph"
    for i in G.vertexes:  # theta(V) iterations
        i.order = float("inf")
        i.color = "white"
        i.parent = None
    v.order = 0
    v.color = "grey"

    queue = [v]
    # Code under takes O(E) time since we go through every edge only once
    while len(queue) != 0:  # O(V) iterations
        u = queue[0]
        for vertex in u.neighbours:  # O(degree(u)) iterations
            if vertex.color == "white":
                vertex.color = "grey"
                vertex.order = u.order + 1
                vertex.parent = u
                queue.append(vertex)
        u.color = "black"


class Node:
    def __init__(self):
        self.order = None
        self.color = None
        self.parent = None
        self.neighbours = None


class Graph:
    def __init__(self):
        self.vertexes = []
