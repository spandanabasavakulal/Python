a = ((4, 'Gfg', 10), (3, 'is', 8), (6, 'Best', 10))
keys = ['key', 'value', 'id']
res = [dict(zip(keys, sub)) for sub in a]
print(res)