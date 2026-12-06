import operator as op
d = {'gfg': [5,6,7,8], 'is': [10,11,7,5], 'best': [6,12,10,8], 'for': [1,2,5]}
y, res = [], []
for v in d.values():
    y.extend(v)
for x in y:
    if op.countOf(res, x) == 0:
        res.append(x)
res.sort()
print(res)