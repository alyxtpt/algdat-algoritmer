# Kruskals algorithm
#
# Runtime: O(E*lg(V)) = O(E*lg(E)),
# since E <= sum(V)
#   = E <= (1/2)*V*(V-1)
#   -> E <= O(V^2)
#   -> lg(E) <= 2lg(V)
#   -> O(lg(E)) = O(lg(V))


def kruskal(G, w):
    A = graph(G.v, [])
    for v in G.e:
        v = set(v)
    edges = G.e.sort()  # sort by ascending weight O(E lg(E)) with merge sort
    for edge in edges:  # theta(E) iterations
        if findSet(edge.u) != findSet(edge.v):
            A.e.append(edge)
            union(
                edge.u, edge.v
            )  # O(alpha(V)) = O(1), where alpha(V) is the inverse Ackerman function


def union(x, y):
    link(findSet(x), findSet(y))


def link(x, y):
    if x.rank > y.rank:
        y.p = x
    else:
        x.p = y
        if y.rank == x.rank:
            y.rank += 1


def findSet(x):
    if x != x.p:
        x.p = findSet(x.p)
    return x.p


class set:
    def __init__(self, p):
        self.p = p
        self.rank = 0


class graph:
    def __init__(self, vertexes, edges):
        self.v = vertexes
        self.e = edges
