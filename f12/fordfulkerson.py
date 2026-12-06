# Ford-Fulkerson
#
# Runtime: O(E*|f*|), where f* is max flow
#
# Note: The method doesn't specify how residual
#       networks, augmenting paths and cuts are
#       implemented, but here
#
#       Residual network: O(E), copy the original G and flip E
#       Augmenting paths: O(V + E), assumed linear to find
#       Cut: O(1), cut the source's or the sink's edges


def ford_fulkerson(G, s, t):
    for edge in G.e:
        edge.f = 0
    G_f = residual(G)
    p = bfs(G_f, s, t)  # or dfs, for linear time
    while p:  # increase in flow happens O(|f*|) times
        p.c = min(p).c  # find the smallest edge capacity in the path
        for edge in p:
            if edge in G.e:
                edge.f += p.c
            else:
                edge.f -= p.c
    maxflow = sum([edge.f for edge in s])
    return maxflow
