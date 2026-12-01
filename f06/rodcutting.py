# Rod cutting problem
#
# Solution: theta(n^2)
#
# input:
# p - table of prices per length
# n - rod length
#
# output:
# maximized value for given rod length


def rodcut(p, n):
    if n == 0:
        return 0
    q = -float("inf")
    for i in range(1, n + 1):
        q = max(q, p[i - 1] + rodcut(p, n - i))
    return q


r = [1, 5, 8, 9, 10, 17, 17, 20, 24, 30]

for x in range(11):
    print(rodcut(r, x))
