tup = (0, 1, 2, 'a', 3)
res = memoryview(bytearray(str(tup), 'utf-8'))
print(res.nbytes)
