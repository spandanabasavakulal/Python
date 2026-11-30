a = [123, 456, 789]
res = [sum(map(int, str(val))) for val in a]
print(res)