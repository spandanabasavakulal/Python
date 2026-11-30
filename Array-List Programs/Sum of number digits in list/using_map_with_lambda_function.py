a = [123, 456, 789]
res = list(map(lambda val: sum(int(digit) for digit in str(val)),a))
print(res)