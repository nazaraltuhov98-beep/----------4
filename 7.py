def zadan7():
    n = int(input())
    r = 0
    f = 1
    c = 1
    while c <= n:
        f = c * f
        r = f + r
        c = 1 + c
    print(r)
zadan7()
