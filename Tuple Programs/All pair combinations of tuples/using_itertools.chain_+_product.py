from itertools import chain, product
t1 = (4, 5)
t2 = (7, 8)
res = list(chain(product(t1, t2), product(t2, t1)))
print(str(res))