a = [1, 2, 3]
b = (4, 5)
c = [6, 7]

# add tuple to list a
a.insert(len(a), b)
print(a)

# add list to tuple b
d = tuple(x for x in b) + tuple(c)
print(d)