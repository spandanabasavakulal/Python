from functools import reduce
a = [10, 20, 30, 40, 50]
res = reduce(lambda x, y: x+y, a)
print(res)