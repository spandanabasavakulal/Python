arr = [[4, 5, 6, 8],
       [1, 2, 3, 1],
       [7, 8, 9, 4],
       [1, 8, 7, 5]]

n = len(arr)
flt = sum(arr, [])
ind = list(range(n)) + [i * n + (n - i - 1) for i in range(1, n - 1)] + [n * (n - 1) + j for j in range(n)]
print(*[flt[i] for i in ind])