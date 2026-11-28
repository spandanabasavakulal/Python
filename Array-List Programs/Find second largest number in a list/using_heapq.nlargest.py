import heapq
a = [10, 20, 4, 45, 99]
res = heapq.nlargest(2,a)
print(res[1])