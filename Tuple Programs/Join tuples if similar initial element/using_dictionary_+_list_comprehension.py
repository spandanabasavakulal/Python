t = [(5, 6), (5, 7), (6, 8), (6, 10), (7, 13)]
temp = {}
for x in t:
    temp[x[0]] = temp.get(x[0], []) + list(x[1:])
res = [(k,) + tuple(v) for k, v in temp.items()]
print(res)