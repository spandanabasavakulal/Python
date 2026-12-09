from collections import Counter
a, b = 8, 4
b1 = bin(a)[2:]
b2 = bin(b)[2:]
pad = abs(len(b1) - len(b2))
if len(b1) > len(b2):
    b2 = '0' * pad + b2
else:
    b1 = '0' * pad + b1
c1 = Counter(b1)
c2 = Counter(b2)
if c1 == c2:
    print("Yes")
else:
    print("No")