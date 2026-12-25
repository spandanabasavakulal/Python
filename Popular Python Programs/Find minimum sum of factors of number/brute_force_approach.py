num = 12
res = num

for i in range(1, num + 1):
    if num % i == 0:
        res = min(res, i + num // i)

print(res)