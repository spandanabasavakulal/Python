from collections import Counter
s = "geeksforgeeks"
k = 3
c = Counter(s)
res = [ch for ch in s if c[ch] == 1]
print(res[k-1] if k <= len(res) else None)