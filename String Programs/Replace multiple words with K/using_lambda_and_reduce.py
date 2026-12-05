from functools import reduce
s = 'Geeksforgeeks is best for geeks and CS'
li = ["best", "Cs", "for"]
k = 'gfg'
res = reduce(lambda s, w: s.replace(w, k), li, s)
print(res)