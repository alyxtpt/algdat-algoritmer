# Topological sort
#
# Uses DFS on DAG's (Directed Acyclic Graph)
#
# Runtime: theta(V + E)


def topologicalSort(G):
    linkedlist = []  # a "linked list"

    dfs(G, linkedlist)
    return linkedlist[::-1]  # reversed


def dfs(G, linkedlist):
    for u in G.vertexes:  # theta(V)
        u.color = "white"
        u.parent = None
    time = 0
    for u in G.vertexes:  # theta(V)
        if u.color == "white":
            dfsVisit(G, u, time, linkedlist)


def dfsVisit(G, v, time, linkedlist):
    time += 1
    v.visited = time
    v.color = "grey"
    for u in v.neighbours:  # Go through every edge recursively -> theta(E)
        if u.color == "white":
            u.parent = v
            dfsVisit(G, u, time, linkedlist)
    time += 1
    v.finished = time
    v.color = "black"
    linkedlist.append(v)  # Add to the linked list for every finished node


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
