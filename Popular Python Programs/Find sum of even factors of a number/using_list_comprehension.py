n = 18
res = [i for i in range(1, n + 1) if n % i == 0 and i % 2 == 0]
print(sum(res))