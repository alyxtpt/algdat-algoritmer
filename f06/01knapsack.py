# 01-knapsack problem
#
# Solution: theta(nW) pseudopolynomic, W = 2^m, where m is amount of bits to represent W
#
# input:
# n - list of tuples (value, weight)
# W - knapsack capacity
#
# output:
# maximized value with W capacity


def knapsack(n, W):
    k = []
    for i in range(len(n) + 1):
        row = []
        for i in range(W + 1):
            row.append(0)
        k.append(row)

    for i in range(1, len(n) + 1):
        for j in range(W + 1):
            x = k[i - 1][j]
            if j < n[i - 1][1]:
                k[i][j] = x
            else:
                y = k[i - 1][j - n[i - 1][1]] + n[i - 1][0]
                k[i][j] = max(x, y)
    return k[len(n)][W]


items = [(60, 10), (100, 20), (120, 30)]

print(knapsack(items, 50))
