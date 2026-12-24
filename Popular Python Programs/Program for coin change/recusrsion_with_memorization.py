S = [1, 2, 3]
n = 4
memo = {}

def helper(amt, idx):
    if (amt, idx) in memo:
        return memo[(amt, idx)]
    if amt == 0:
        return 1
    if amt < 0 or idx >= len(S):
        return 0
    memo[(amt, idx)] = helper(amt - S[idx], idx) + helper(amt, idx + 1)
    return memo[(amt, idx)]

print(helper(n, 0))