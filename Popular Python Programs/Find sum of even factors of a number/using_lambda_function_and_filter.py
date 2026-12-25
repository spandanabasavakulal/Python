n = 18
fac = [i for i in range(1, n + 1) if n % i == 0]
res = list(filter(lambda x: x % 2 == 0, fac))
print(sum(res))