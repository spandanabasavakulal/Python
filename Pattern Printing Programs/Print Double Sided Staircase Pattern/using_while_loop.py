n = 10
i = 1
while i <= n:
    k = i + 1 if i % 2 != 0 else i
    print(" " * (n-k) + (" * " * k))
    i += 1