import heapq
a = [(1, 3), (4, 1), (2, 2)]
res = heapq.nsmallest(len(a), a, key = lambda x: x[1])
print(res)