import math
X, K = 83, 5
MIN = 10 ** (K - 1)
res = math.ceil(MIN / X) * X
print(res)