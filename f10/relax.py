# Relax
#
# Runtime: O(1)


def relax(u, v, w):
    if v.key > u.key + w:
        v.key = u.key + w
        v.p = u


class Node:
    def __init__(self):
        self.key = None
        self.p = None
