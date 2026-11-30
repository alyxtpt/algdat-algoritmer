# Select
#
# Runtime: theta(n)


def select(x, k):
    x[k], x[-1] = x[-1], x[k]
    pivot = x[-1]
    j = -1
    for i in range(len(x) - 1):
        if x[i] <= pivot:
            j += 1
            x[j], x[i] = x[i], x[j]
    x[-1], x[j + 1] = x[j + 1], x[-1]

    return j + 1


a = [1, 4, 3, 4, 1, -1, 2]
select(a, 2)
print(a)
