def zadan8():
    n = int(input())
    c = 1
    while c <= n:
        d = 1
        while d <= c:
            print(d, end='')
            d = 1 + d
        print()
        c += 1
zadan8()
