# Binary search
#
# Kjøretid theta(lg(n))


def bisect(a, l, r, v):
    if l <= r:
        q = (l + r) // 2
        if v == a[q]:
            return q
        elif v < a[q]:
            return bisect(a, l, q - 1, v)
        else:
            return bisect(a, q + 1, r, v)
    else:
        return None


def iterativeBisect(a, l, r, v):
    while l <= r:
        q = (l + r) // 2
        if v == a[q]:
            return q
        elif v < a[q]:
            r = q - 1
        else:
            l = q + 1
    return None


x = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

print(iterativeBisect(x, 0, len(x), 2))
print(bisect(x, 0, len(x), 2))
