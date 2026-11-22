from collections import deque
arr = [1,2,3,4,5,6,7]
d = 2
res = deque(arr)
res.rotate(-d)
print(list(res))