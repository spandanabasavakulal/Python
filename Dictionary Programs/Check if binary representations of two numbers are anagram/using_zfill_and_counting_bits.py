a, b = 8, 4
b1 = bin(a)[2:].zfill(32)
b2 = bin(b)[2:].zfill(32)
c1 = [b1.count('0'), b1.count('1')]
c2 = [b2.count('0'), b2.count('1')]
if c1 == c2:
    print("Yes")
else:
    print("No")