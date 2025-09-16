def zadan10():
    n = int(input())
    k = int(input())
    f, d = 0, 1
    s = 0
    while s < k - 1:
        f, d = d, f + d
        s += 1
    v = 0
    u = 0
    while u < n:
        v += f
        f, d = d, f + d
        u += 1
    print(v)
zadan10()
