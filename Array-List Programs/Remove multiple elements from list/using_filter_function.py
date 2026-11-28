a = [10, 20, 30, 40, 50, 60, 70]
remove = {20, 40, 60}
a = list(filter(lambda x: x not in remove, a))
print(a)