def zadan3():
    print('Число А')
    A = int(input())
    print('Число B')
    B = int(input())
    c = A
    while c >= B:
        if c % 2 != 0:  
            print(c)
        c -= 1
zadan3()
