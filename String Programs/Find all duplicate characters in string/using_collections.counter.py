from collections import Counter
s = "GeeksforGeeks"
d = Counter(s)
res = [c for c, cnt in d.items() if cnt > 1]
print(res)