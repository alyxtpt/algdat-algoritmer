# Cuts for flow networks
#
# Note: A minimum cut is a cut whose capacity is
#       minimum across all possible cuts of the network


def cut(S, T, e):
    from_S_to_T = []
    from_T_to_S = []
    for edge in e:
        if edge[0] in S and edge[1] in T:
            from_S_to_T.append(edge)
        elif edge[0] in T and edge[1] in S:
            from_T_to_S.append(edge)

    flow = sum(edge.f for edge in from_S_to_T) - sum(edge.f for edge in from_T_to_S)
    capacity = sum(edge.c for edge in from_S_to_T)

    return flow, capacity
