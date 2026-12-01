# Binary search tree
#
# Each node has at most 2 children
# left < root < right
# Duplicates may be handled by letting them be on one side
#
# Traversing: theta(n)
# Search: O(h)
# Minimum: O(h)
# Successor: O(h)
# Insert: O(h)
# Delete: O(h)
# h = tree height, usually lg(n)


class Node:
    def __init__(self, key, p=None, left=None, right=None):
        self.p = p
        self.left = left
        self.right = right
        self.key = key


class Tree:
    def __init__(self, root):
        self.root = root
        self.nodes = []

    def addNode(self, x):
        self.nodes.append(x)

    def removeNode(self, x):
        self.nodes.remove(x)


def inorderTraversal(x):
    if x != None:
        inorderTraversal(x.left)
        print(x.key)
        inorderTraversal(x.right)


def search(x, k):
    if x == None or k == x.key:
        return x
    if k < x.key:
        return search(x.left, k)
    else:
        return search(x.right, k)


def minimum(x):
    while x.left != None:
        x = x.left
    return x


def maximum(x):
    while x.right != None:
        x = x.right
    return x


def successor(x):  # finds the lowest node that has a bigger key than x
    if x.right != None:
        return maximum(x)
    else:
        y = x.p
        while y != None and x == y.right:
            x = y
            y = y.p
        return y


# predecessor() is the equivalent to the mirror of successor()


def insert(t, z):
    t.addNode(z)
    x = t.root
    y = None
    while x != None:
        y = x
        if z.key < x.key:
            x = x.left
        else:
            x = x.right
    z.parent = y
    if y == None:  # only if insert(None, z) is called
        t.root = z
    elif z.key < y.key:
        y.left = z
    else:
        y.right = z


def transplant(t, u, v):
    if u.p == None:
        t.root = v
    elif u == u.p.left:
        u.p.left = v
    else:
        u.p.right = v
    if v != None:
        v.p = u.p
        t.removeNode(u)
        t.addNode(v)


def delete(t, z):
    if z.left == None:
        transplant(t, z, z.right)
    elif z.right == None:
        transplant(t, z, z.left)
    else:
        y = minimum(z.right)
        if y != z.right:
            transplant(t, y, y.right)
            y.right = z.right
            y.right.parent = y
        transplant(t, z, y)
        y.left = z.left
        y.left.p = y
