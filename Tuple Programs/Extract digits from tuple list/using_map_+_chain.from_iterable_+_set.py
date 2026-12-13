from itertools import chain
t = [(15, 3), (3, 9), (1, 10), (99, 2)]
s = map(str, chain.from_iterable(t))
res = {d for n in s for d in n}
print(res)