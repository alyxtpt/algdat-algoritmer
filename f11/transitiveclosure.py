# Transistive closure
#
# Runtime: theta(V^3)


def transiste_closure(graph):
    n = len(graph.v)
    T = [[1 if i == j or (i, j) in graph.e else 0 for i in range(n)] for j in range(n)]
    for k in range(n):
        for j in range(n):
            for i in range(n):
                T[i][j] = T[i][j] or (T[i][k] and T[k][j])

    return T
