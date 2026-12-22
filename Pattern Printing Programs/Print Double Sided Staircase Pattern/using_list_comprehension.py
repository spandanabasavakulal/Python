n = 10
[print(" " * (n - (i + 1 if i % 2 != 0 else i)) + (" * " * (i + 1 if i % 2 != 0 else i))) for i in range(1, n + 1)]