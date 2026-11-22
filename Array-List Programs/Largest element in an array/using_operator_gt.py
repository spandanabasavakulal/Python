import operator
arr = [2, 1, 7, 3, 0]
res = 0
for i in arr:
    if operator.gt(i, res):
        res = i
print(res)