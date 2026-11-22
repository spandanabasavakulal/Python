arr = [12, 10, 5, 6, 52, 36]
k = 2
x = arr[:k]
y = arr[k:]
y.extend(x)
print(y)