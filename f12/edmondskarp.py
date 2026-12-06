# Edmonds-Karp
#
# Runtime: O(V*E^2)
#
# Note: Identical to Ford Fulkerson, but requires bfs
#       to ensure that the augmenting path chosen has the
#       fewest edges. Total number of flow augmentations
#       is O(VE)


def edmonds_karp(G, s, t):
    for edge in G.e:
        edge.f = 0
    G_f = residual(G)
    p = bfs(G_f, s, t)  # O(V + E) -> O(E)
    while p:  # increase in flow happens O(VE) times
        p.c = min(p).c
        for edge in p:
            if edge in G.e:
                edge.f += p.c
            else:
                edge.f -= p.c
    maxflow = sum([edge.f for edge in s])
    return maxflow
