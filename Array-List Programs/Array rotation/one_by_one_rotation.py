arr = [1, 2, 3, 4, 5, 6, 7]
d = 2
n = len(arr)
for i in range(d):
    arr.append(arr.pop(0))
print(arr)