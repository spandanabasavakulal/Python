from functools import reduce
import operator
a = [[1,4,5], [7,3], [4], [46,7,3]]
b = [ele for sub in a for ele in sub]
res = reduce(operator.mul, b, 1)
print(res)