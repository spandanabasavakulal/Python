arr = [6, 5, 4, 4]
incr = all(a <= b for a, b in zip(arr, arr[1:]))
decr = all(a >= b for a, b in zip(arr, arr[1:]))
print(incr or decr)