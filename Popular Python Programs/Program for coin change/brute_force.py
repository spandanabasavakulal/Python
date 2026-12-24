S = [1, 2, 3]
n = 4
def count(coins, m, N):
    if N == 0:
        return 1
    if N < 0:
        return 0
    if m <= 0 and N >= 1:
        return 0
    return count(coins, m - 1, N) + count(coins, m, N - coins[m - 1])
print(count(S, len(S), n))