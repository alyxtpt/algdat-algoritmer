# Radix sort
#
# Best case: theta(n)
# Worst case: theta(d(n+k)), if the stable sort it uses takes theta(n+k) time
# Average case: theta(d(n+k))
#
# General runtime: O(d(n+k))


def radixSort(x, k):
    n = len(x)
    if n == 0:
        return x

    exp = 1
    while k // exp > 0:
        x = countingSortDigit(x, exp)
        exp *= 10

    return x


def countingSortDigit(x, k):
    if not len(x):
        return []
    c = [0] * 10
    for num in x:
        i = (num // k) % 10
        c[i] += 1
    for i in range(1, 10):
        c[i] += c[i - 1]
    out = [0] * len(x)
    for i in range(len(x) - 1, -1, -1):
        d = (x[i] // k) % 10
        b = c[d] - 1
        out[b] = x[i]
        c[d] -= 1
    return out


a = [12, 150, 0, 3]
print(radixSort(a, 150))
