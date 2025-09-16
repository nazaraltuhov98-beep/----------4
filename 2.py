def zadan2():
    print('Число А')
    A = int(input())
    print('Число B')
    B = int(input())
    
    
    if A < B:
        d = A
        while d <= B:
            print(d)
            d += 1
    else:
        x = A
        while x >= B:
            print(x)
            x -= 1

zadan2()
