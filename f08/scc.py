# Strongly connected components
#
# 1.    Use DFS on a graph to load a vertex onto a stack
#       after the vertex is black/finished
#
# 2.    Transpose the graph
#
# 3.    Pop vertexes from the stack, for each
#       vertex popped from the stack, do a DFS
#       and pop every vertex visited.
#
# If a DFS is finished before the stack is empty in 3.,
# an SCC has been found, repeat 3. Continue until
# stack is empty. Times DFS used is therefore
# equivalent to amount of SCC's in the graph.
#
# Runtime: Theta(V + E)


def fillOrder(u, adj, visited, st):
    visited[u] = True

    for v in adj[u]:
        if not visited[v]:
            fillOrder(v, adj, visited, st)

    st.append(u)


# DFS on the transpose graph to find one SCC
def dfsTranspose(u, transpose, visited):
    visited[u] = True

    for v in transpose[u]:
        if not visited[v]:
            dfsTranspose(v, transpose, visited)


def countSCC(adj):
    n = len(adj)
    transpose = [[] for _ in range(n)]

    # Build the transpose graph
    for u in range(n):
        for v in adj[u]:
            transpose[v].append(u)

    st = []
    visited = [False] * n

    # First DFS: store vertices by finishing time
    for i in range(n):
        if not visited[i]:
            fillOrder(i, adj, visited, st)

    # Reset visited for the second DFS
    visited = [False] * n

    sccCount = 0

    # Process vertices in decreasing finishing order
    while st:
        u = st.pop()

        if not visited[u]:
            # Each DFS gives one strongly connected component
            dfsTranspose(u, transpose, visited)
            sccCount += 1

    return sccCount


# Directed Graph:
#     0 ---> 1
#     ^      |
#     |      v
#     +----- 2 ---> 3 ---> 4
adj = [[1], [2], [0, 3], [4], []]

print(countSCC(adj))
