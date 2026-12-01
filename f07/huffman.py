# Huffman codes
#
# Huffman uses a greedy algorithm to compress data
# Specifically a min-priority queue to build a full binary tree
# to compute a prefix-free codeword for each character


def huffman(c):
    buildminheap(c)
    for i in range(len(c) - 1):
        x = extractmin(c)
        y = extractmin(c)
        z = Node(x.key + y.key)
        z.left = x
        z.right = y
        insert(c, z)
    return extractmin(c)


class Node:
    def __init__(self, key, character=None):
        self.key = key
        self.left = None
        self.right = None
        self.character = character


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


def encoding(node, code=""):
    out = {}
    traverse(node, out, code)
    return out


def traverse(node, out, code, stri=""):
    code += stri

    if node.character != None:
        out[node.character] = code
    else:
        traverse(node.left, out, code, "0")
        traverse(node.right, out, code, "1")
    code = code[:-1]


a = Node(12, "a")
b = Node(5, "b")
c = Node(9, "c")
d = Node(13, "d")
e = Node(16, "e")
f = Node(45, "f")
arr = [a, b, c, d, e, f]
root = huffman(arr)
print(encoding(root))
