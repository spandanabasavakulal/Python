import numpy as np
l = [2, 6, 41, 85, 0, 3, 7, 6, 10]
n = 3
arr = np.array(l)
print (arr[np.argsort(arr)[-n:]])