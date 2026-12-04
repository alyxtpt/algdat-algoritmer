# Prims algorithm
#
# Runtime: O(E*lg(V))
#
# O(V) + O(V) + V * O(lg(V)) + O(E) * O(lg(V)) =
# O(V*lg(V)) + O(E*lg(V)) =
# O(E*lg(V)), E >= V - 1 --> V = O(E) (For a connected graph)
#
# Sidenote: A Fibonacci heaps ExtractMin takes O(lg(V)) amortized time and,
#           Insert and DecreaseKey take O(1). Therefore if Prims algorithm
#           uses a Fibonacci heap, the runtime will be O(E + V*lg(V))


def prim(G, w, r):
    for u in G.v:  # O(V)
        u.key = float("inf")
        u.p = None
    r.key = 0
    min_q = [v for v in G.v]
    buildminheap(min_q)  # O(V)
    while len(min_q):  # V
        u = extractmin(min_q)  # O(lg(V))
        for v in u.neighbours:  # O(E)
            if v in min_q and w[u][v] < v.key:
                v.p = u
                v.key = w[u][v]
                decreasekey(min_q, v, w[u][v])  # O(lg(V))


def minheapify(x, i):
    l = 2 * i
    r = 2 * i + 1
    if l <= len(x) and x[l - 1].key < x[i - 1].key:
        smallest = l
    else:
        smallest = i
    if r <= len(x) and x[r - 1].key < x[smallest - 1].key:
        smallest = r
    if smallest != i:
        x[smallest - 1], x[i - 1] = x[i - 1], x[smallest - 1]
        minheapify(x, smallest)


def buildminheap(x):
    for i in range(len(x) // 2, 0, -1):
        minheapify(x, i)


def extractmin(x):
    if len(x) < 1:
        print("heap underflow")
    min = x[0]
    x[0] = x[len(x) - 1]
    x.pop()
    minheapify(x, 1)
    return min


def decreasekey(x, i, k):
    if k > i:
        print("new key is bigger than old")
    for c in range(len(x)):
        if x[c].key == i:
            index = c + 1
            x[c].key = k
            break
    parent = index // 2
    while index > 1 and x[parent - 1].key > x[index - 1].key:
        x[parent - 1], x[index - 1] = x[index - 1], x[parent - 1]
        index = index // 2
        parent = index // 2


def insert(x, i):
    sentinel = float("inf")
    senti = Node(sentinel)
    senti.left = i.left
    senti.right = i.right
    x.append(senti)
    decreasekey(x, sentinel, i.key)


class Graph:
    def __init__(self, vertexes, edges):
        self.v = vertexes
        self.e = edges


class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None
        self.p = None
        self.neighbours = []
