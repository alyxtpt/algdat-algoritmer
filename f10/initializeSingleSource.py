# Initialize single source
#
# Runtime: theta(V)


def iss(G, s):
    for v in G.v:
        v.key = float("inf")
        v.p = None
    s.key = 0
