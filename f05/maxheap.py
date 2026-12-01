# Max heap
#
# Can be represented with a binary tree or list.
#
# root < left & right (<= for including duplicates)
#
# Min heap is the equivalent of the mirrored version
# of max heap.
#
# Max-heapify: O(lg(n))
# Build-max-heap: O(n)
# Extract-max: O(lg(n))
# Heapsort: O(n*lg(n))


def maxHeapify(a, i):
    l = 2 * i
    r = 2 * i + 1
    if l <= len(a) and a[l - 1] > a[i - 1]:
        largest = l
    else:
        largest = i
    if r <= len(a) and a[r - 1] > a[largest - 1]:
        largest = r
    if largest != i:
        a[i - 1], a[largest - 1] = a[largest - 1], a[i - 1]
        maxHeapify(a, largest)


def buildMaxHeap(a):
    # Start at index i = floor(n/2), since all elements after
    # are leaf nodes and therefore trivially max-heapified
    for i in range(int(len(a) / 2), 0, -1):
        maxHeapify(a, i)


def extractMax(a):
    if len(a) < 1:
        return "heap underflow"
    max = a[0]
    a[0] = a[len(a) - 1]
    a.pop()
    maxHeapify(a, 1)
    return max


def heapsort(a):
    buildMaxHeap(a)
    out = []
    for i in range(len(a)):
        out.append(extractMax(a))
    return out[::-1]


a = [4, 1, 3, 2, 16, 9, 10, 14, 8, 7]

print(heapsort(a))
