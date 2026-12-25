n, s = 12, 4
dp = [[0] * (s + 1) for _ in range(n + 1)]

for i in range(n + 1):
    dp[i][0] = 1

for i in range(1, n + 1):
    for j in range(1, s + 1):
        if i < 2 * j - 1:
            dp[i][j] = 0
        else:
            dp[i][j] = dp[i - 1][j] + dp[i - 2][j - 1]

print(dp[n][s])