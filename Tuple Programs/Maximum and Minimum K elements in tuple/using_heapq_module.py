import heapq
tup = (5, 20, 3, 7, 6, 8)
K = 2
s = heapq.nsmallest(K, tup)
l = heapq.nlargest(K, tup)
print(s)
print(l)