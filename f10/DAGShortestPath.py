# Directed acyclic graphs shortest path
#
# Runtime: theta(V + E)


def dagshortestpath(G, w, s):
    sorted = topologicalsort(G)
    # Initialize single source: theta(V)
    for u in G.v:
        u.key = float("inf")
        u.p = None
    s.key = 0

    for u in sorted:
        for v in u.neighbours:
            # relax(u, v, w)
            if v.key > u.key + w[u][v]:
                v.key = u.key + w[u][v]
                v.p = u
