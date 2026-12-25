n = 18
nums = [str(i) for i in range(1, n + 1)]
fac = [int(i) for i in nums if n % int(i) == 0 and int(i) % 2 == 0]
print(sum(fac))