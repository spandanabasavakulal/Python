from functools import reduce
arr1 = [100, 10, 5, 25, 35, 14]
n1 = 11
rem1 = reduce(lambda x, y: (x*y) % n1, arr1)
print(rem1)