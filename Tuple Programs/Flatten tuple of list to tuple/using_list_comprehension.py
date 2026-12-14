tup = ([5, 6], [6, 7, 8, 9], [3])
res = tuple(x for sublist in tup for x in sublist)
print(res)