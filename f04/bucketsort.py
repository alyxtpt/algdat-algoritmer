# Bucket sort
#
# Best case: theta(n+k)
# Worst case: theta(n^2)
# Average case: theta(n+k+n^2/k)
#
# General runtime: O(n^2)


def bucketSort(x, k):
    buckets = []
    for i in range(len(x)):
        buckets.append([])
    for i in range(len(x)):
        index = int(len(x) * x[i] / (k + 1))
        buckets[index].append(x[i])
    out = []
    for bucket in buckets:
        out.extend(insertionSort(bucket))

    return out


def insertionSort(x):
    for i in range(len(x) - 1):
        minst_index = i
        for j in range(i + 1, len(x)):
            if x[minst_index] > x[j]:
                minst_index = j
        a = x[minst_index]
        x[minst_index] = x[i]
        x[i] = a
    return x


a = [1, 3, 100, 0, 2, 23]
print(bucketSort(a, 100))
