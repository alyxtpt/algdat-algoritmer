# Bellman Ford
#
# Can be used on graphs with negative weights
# and detect negative cycles
#
# Runtime: O(V^2 + V*E), O(VE) when |E| = Omega(|V|) (bigger or equal to a MST)
#
# theta(V) + O(V + E) * (V - 1) + O(V + E) =
# theta(V) + O(V^2 + V*E - V - E) + O(V + E) =
# O(V^2 + V*E)


def bellman_ford(G, w, s):
    # Initialize single source: theta(V)
    for u in G.v:
        u.key = float("inf")
        u.p = None
    s.key = 0

    for i in range(len(G.v) - 1):  # V - 1 iterations
        for (
            u
        ) in G.v:  # O(V + E), V for overhead, E for summing each deg(u) for all u in V
            for v in u.neighbours:  # deg(u) iterations
                # relax(u, v, w)
                if v.key > u.key + w[u][v]:
                    v.key = u.key + w[u][v]
                    v.p = u

    for u in G.v:  # O(V + E)
        for v in u.neighbours:
            if v.key > u.key + w[u][v]:
                return False

    return True
