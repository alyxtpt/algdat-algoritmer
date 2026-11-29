# Insertion sort
#
# Best case: theta(n*lg(n))
# Worst case: theta(n*lg(n))
# Average case: theta(n*lg(n))
#
# General runtime: theta(n*lg(n))

import math


def mergesort(x):
    n = len(x)
    if n <= 1:
        return x

    n = math.floor(n / 2)
    l = mergesort(x[:n])
    r = mergesort(x[n:])

    i = 0
    j = 0
    k = 0

    while i < len(l) and j < len(r):
        if l[i] < r[j]:
            x[k] = l[i]
            i += 1
        else:
            x[k] = r[j]
            j += 1
        k += 1

    while i < len(l):
        x[k] = l[i]
        i += 1
        k += 1
    while j < len(r):
        x[k] = r[j]
        j += 1
        k += 1

    return x


a = [4, 1, 2, 6, 6, 6, 23, 3, 3, 2, 3, -1, 4]

print(mergesort(a))
