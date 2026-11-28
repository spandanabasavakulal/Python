start, end = -10, 0
n = list(map(lambda x: x if x < 0 else None, range(start, end+1)))
n = [num for num in n if num is not None]
print(n)