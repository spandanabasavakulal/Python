x, y = 2, 7
res = []
for n in range(x, y+1):
    if n <= 1:
        continue
    is_prime = True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            is_prime = False
            break
    if is_prime:
        res.append(n)
print(res if res else "No")