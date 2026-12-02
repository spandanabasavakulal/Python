from itertools import zip_longest
t1 = [['Gfg', 'good'], ['is', 'for'], ['Beast']]
res = [''.join(col) for col in zip_longest(*t1, fillvalue='')]
print(str(res))