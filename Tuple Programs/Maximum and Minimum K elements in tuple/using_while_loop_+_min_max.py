tup = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9)
K = 2
t1 = list(tup)
m1 = []
m2 = []
i = 0
while i < K:
    val = min(t1)
    m1.append(val)
    t1.remove(val)
    i += 1
i = 0
while i < K:
    val = max(t1)
    m2.append(val)
    t1.remove(val)
    i += 1
m1.sort()
m2.sort(reverse = True)
print(m1)
print(m2)