arr = [1, 2, 3, 4, 5, 6, 7]
d = 2
n = len(arr)
# reverse first d elements
arr[:d] = reversed(arr[:d])
# reverse remaining elements
arr[d:] = reversed(arr[d:])
# reverse entire array
arr.reverse()
print(arr)