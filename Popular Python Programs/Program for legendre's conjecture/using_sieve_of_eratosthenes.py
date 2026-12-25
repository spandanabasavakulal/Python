n = 10
lmt = (n + 1) * (n + 1)
p = [True] * (lmt + 1)
p[0] = p[1] = False

for i in range(2, int(lmt ** 0.5) + 1):
    if p[i]:
        for j in range(i * i, lmt + 1, i):
            p[j] = False

res = [i for i in range(n * n, lmt) if p[i]]
for p in res:
    print(p)