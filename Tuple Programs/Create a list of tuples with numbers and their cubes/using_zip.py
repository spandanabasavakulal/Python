a = [1, 2, 3, 4, 5]
res = list(zip(a, [n**3 for n in a]))
print(res)