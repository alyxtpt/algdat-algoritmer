# Floyd Warshall
#
# Runtime: theta(V^3)
#
# Note: negative weights accepted, vicious cycles are not.


def floyd_warshall(graph, W):
    n = len(graph.v)
    D = W

    for k in range(n):
        for j in range(n):
            for i in range(n):
                D[i][j] = min(D[i][j], D[i][k] + D[k][j])

    return D
