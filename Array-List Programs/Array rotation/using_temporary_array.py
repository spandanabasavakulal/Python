arr = [ 1, 2, 3, 4, 5, 6, 7,]
d = 2
n= len(arr)
temp = arr[:d]
arr[:n-d] = arr[d:]
arr[n-d:] = temp
print(arr)