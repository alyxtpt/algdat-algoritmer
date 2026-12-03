# Depth first search
#
# Runtime: theta(V + E)


def dfs(G):
    for u in G.vertexes:  # theta(V)
        u.color = "white"
        u.parent = None
    time = 0
    for u in G.vertexes:  # theta(V)
        if u.color == "white":
            dfsVisit(G, u, time)


def dfsVisit(G, v, time):
    time += 1
    v.visited = time
    v.color = "grey"
    for u in v.neighbours:  # Go through every edge recursively -> theta(E)
        if u.color == "white":
            u.parent = v
            dfsVisit(G, u, time)
    time += 1
    v.finished = time
    v.color = "black"


class Node:
    def __init__(self):
        self.visited = None
        self.finished = None
        self.color = None
        self.parent = None
        self.neighbours = []


class Graph:
    def __init__(self):
        self.vertexes = []
