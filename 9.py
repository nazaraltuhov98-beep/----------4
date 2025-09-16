def zadan9():
    n = int(input())
    if n <= 0:
        print(0)
        return
    f, d = 0, 1
    c = 0
    t = 0
    while t < n:
        c += f
        f, d = d, f + d
        t += 1
    print(c)
zadan9()
