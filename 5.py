def zadan5():
    n = int(input())
    r = 0
    f = 1
    while f <= n:
        r += f ** 3
        f = f + 1
    print(r)
zadan5()
