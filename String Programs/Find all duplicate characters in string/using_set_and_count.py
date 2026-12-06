s = "GeeksforGeeks"
res = []
for c in set(s):
    if s.count(c) > 1:
        res.append(c)
print(res)