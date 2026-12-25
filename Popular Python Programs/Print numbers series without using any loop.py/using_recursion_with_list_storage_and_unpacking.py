def series(n, k):
    return [n] if n <= 0 else [n] + series(n - k, k) + [n]

N, K = 20, 6
print(*series(N, K))