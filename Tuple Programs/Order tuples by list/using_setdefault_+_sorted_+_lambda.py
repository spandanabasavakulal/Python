t = [('Gfg', 3), ('best', 9), ('CS', 10), ('Geeks', 2)]
l = ['Geeks', 'best', 'CS', 'Gfg']
temp = {}
for key, ele in enumerate(l):
    temp.setdefault(ele, []).append(key)
res = sorted(t, key=lambda ele: temp[ele[0]].pop())
print(res)