t = [(15, 3), (3, 9), (1, 10), (99, 2)]

temp = ''.join([str(i) for s1 in t for i in s1])
res = [int(i) for i in set(temp)]
print(res)