arr = [6, 5, 4, 4]
incr = sorted(arr) == arr
decr = sorted(arr, reverse=True) == arr
print(incr or decr)