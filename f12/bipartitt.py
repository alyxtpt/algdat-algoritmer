# Bipartite matching
#
# Runtime: O(E*|f*|) or O(V*E^2)
#
# Uses either Ford Fulkerson or Edmonds-Karp
# to find maximum bipartite matching


def bipartite(graph):
    G = Graph()
    G.v = graph.v

    s = Node()
    t = Node()

    G.v.add(s)
    G.v.add(t)
    for vertex in graph.L.v:
        G.e.add((s, vertex))
    for edge in graph.L.e:
        G.e.add(edge)
    for vertex in graph.R.v:
        G.e.add((vertex, t))

    edmonds_karp(G, s, t)  # for O(V*E^2) runtime
    ford_fulkerson(G, s, t)  # for O(E*|f*|) runtime

    G.remove(s)
    G.remove(t)
    return G
