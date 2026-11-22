arr = [12, 10, 5, 6, 52, 36]
k = 2
n = len(arr)
res = [arr[(i+k)%n] for i in range(n)]
print(res)