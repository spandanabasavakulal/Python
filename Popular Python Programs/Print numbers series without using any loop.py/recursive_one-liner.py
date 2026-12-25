f = lambda n, k: print(n, end=" ") or (f(n - k, k) or print(n, end=" ")) if n > 0 else print(n, end=" ")
f(20, 6)