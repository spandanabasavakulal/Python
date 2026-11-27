from functools import reduce
from operator import mul
a = [2, 4, 8, 3]
res = reduce(mul,a)
print(res)