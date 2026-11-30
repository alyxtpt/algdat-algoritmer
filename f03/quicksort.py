# Quicksort
#
# Best case: theta(n*lg(n))
# Worst case: theta(n^2)
# Average case: theta(n*lg(n))
#
# General runtime: O(n^2)


def quicksort(x, lo, hi):
    if hi > lo:
        q = partition(x, lo, hi)
        quicksort(x, lo, q - 1)
        quicksort(x, q + 1, hi)

    return x


# randomized pivot -> randomized quicksort -> worst case sjeldnere -> general runtime: O(n*lg(n))


def partition(x, lo, hi):
    pivot = x[hi]
    i = lo - 1
    for j in range(lo, hi):
        if x[j] <= pivot:
            i += 1
            x[i], x[j] = x[j], x[i]
    x[i + 1], x[hi] = x[hi], x[i + 1]
    return i + 1


a = [13, 3, 4, 1, 24, 5, -1, 32, 2, 5]
quicksort(a, 0, len(a) - 1)
print(a)
