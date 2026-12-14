t = [('Gfg', 3), ('best', 9), ('CS', 10), ('Geeks', 2)]
l = ['Geeks', 'best', 'CS', 'Gfg']
temp = dict(t)
res = [(key, temp[key]) for key in l]
print(res)