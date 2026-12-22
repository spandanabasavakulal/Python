def pattern(n, space=0):
    if n > 0:
        print(' '* space + '*' * n)
        pattern(n-1, space + 1)
pattern(5)