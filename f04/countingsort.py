# Counting sort
#
# Best case: theta(n)
# Worst case: theta(n+k)
# Average case: theta(n+k)
#
# General runtime: O(n+k)


def countingSort(x, k):
    c = [0]
    for i in range(k):
        c.append(0)
    for i in x:
        c[i] += 1
    for i in range(len(c) - 1):
        c[i + 1] += c[i]
    b = x[::-1]
    for i in b:
        x[c[i] - 1] = i
        c[i] -= 1
    return x


a = [4, 3, 1, 0, 3, 4, 4, 6]
print(countingSort(a, 6))
