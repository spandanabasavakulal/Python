d = {'a':100, 'b': 200, 'c': 300}
res = sum(map(lambda key: d[key], d))
print(res)