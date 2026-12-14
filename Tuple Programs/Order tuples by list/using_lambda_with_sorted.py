t = [('Gfg', 10), ('best', 3), ('CS', 8), ('Geeks', 7)]
l = ['Geeks', 'best', 'CS', 'Gfg']
res = sorted(t, key=lambda x: l.index(x[0]))
print(res)