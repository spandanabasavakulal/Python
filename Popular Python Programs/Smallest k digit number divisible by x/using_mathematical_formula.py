import math
X, K = 83, 5
MIN = 10 ** (K - 1)

if MIN % X == 0:
    res = MIN
else:
    res = ((MIN + X) - ((MIN + X) % X))

print(res)