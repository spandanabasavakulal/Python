t1 = [(4, 5), (4, ), (8, 6, 7), (1, ), (3, 4, 6, 7)]
K = 1
n1 = list(map(lambda x: x, filter(lambda x: len(x) != K, t1)))
print(n1)