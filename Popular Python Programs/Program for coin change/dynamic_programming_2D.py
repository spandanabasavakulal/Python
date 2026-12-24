S = [1, 2, 3]
m = len(S)
n = 4
t = [[0 for _ in range(m)] for _ in range(n + 1)]

for i in range(m):
    t[0][i] = 1

for i in range(1, n + 1):
    for j in range(m):
        x = t[i - S[j]][j] if i - S[j] >= 0 else 0
        y = t[i][j - 1] if j >= 1 else 0
        t[i][j] = x + y

print(t[n][m - 1])