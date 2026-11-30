from itertools import compress
a = [(1,2), (), (3,4), (), (5)]
res = list(compress(a, [bool(t) for t in a]))
print(res)