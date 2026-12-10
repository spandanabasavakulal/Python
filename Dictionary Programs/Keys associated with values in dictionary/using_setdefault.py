d = {'gfg': [1,2,3], 'is': [1,4], 'best': [4,2]}
res = {}
for key, vals in d.items():
    for v in vals:
        res.setdefault(v, []).append(key)
print(res)