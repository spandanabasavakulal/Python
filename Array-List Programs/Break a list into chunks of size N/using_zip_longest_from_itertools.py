from itertools import zip_longest
a = [1,2,3,4,5,6,7,8]
n = 3
res = [list(filter(None, group)) for group in zip_longest(*[iter(a)]*n)]
print(res)