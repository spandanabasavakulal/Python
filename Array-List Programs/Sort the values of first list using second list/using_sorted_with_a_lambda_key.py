a = ['m', 'n', 'o', 'p']
b = [4,1,3,2]
res = sorted(a, key=lambda x: b[a.index(x)])
print(res)