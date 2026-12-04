# Djikstra
#
# Can not be used on graphs with negative weights
#
# Runtime with sorted array: O(V^2 + E) = O(V^2)
#
# Runtime with Fibonacci heap: O(E + V*lg(V))
#
# Runtime with binary-heap: O((V + E)*lg(V)) -> O(E*lg(V)), when |E| = Omega(|V|)
#
# theta(V) + theta(V) + O(lg(V)) + O(V*lg(V)) + O(E)*O(lg(V)) =
# O((V + E)*lg(V))
#


def djikstra(G, w, s):
    # Initialize single source: theta(V)
    for u in G.v:
        u.key = float("inf")
        u.p = None
    s.key = 0

    S = []
    minQ = [v for v in G.v]  # theta(V)
    buildminheap(minQ)  # O(lg(V))
    while len(minQ):
        u = extractmin(minQ)  # O(lg(V))
        S.append(u)
        for v in u.neighbours:  # summing deg(u) for every u in V -> O(E)
            # relax(u, v, w)
            if v.key > u.key + w[u][v]:
                v.key = u.key + w[u][v]
                v.p = u

                decreasekey(minQ, v, v.key)  # O(lg(V))
