# Print all pairs shortest path
#
# Runtime: O(1)
#
# Note: P - a predecessor matrix where P[i][j] represents the
#           vertex before j on the shortest path from i to j


def print_apsp(P, i, j):
    if i == j:
        print(i)
    elif P[i][j] == None:
        print(f"No path from {i} to {j} exists")
    else:
        print_apsp(P, i, P[i][j])
        print(j)
