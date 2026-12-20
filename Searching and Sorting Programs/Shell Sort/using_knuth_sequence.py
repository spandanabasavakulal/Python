def shell_knuth(a):
    n = len(a)
    g = 1
    while g < n/3:
        g = 3*g + 1
    while g > 0:
        for i in range(g, n):
            t = a[i]
            j = i
            while j >= g and a[j-g] > t:
                a[j] = a[j-g]
                j -= g
            a[j] = t
        g //= 3
arr = [12, 34, 54, 2, 3]
shell_knuth(arr)
print(arr)