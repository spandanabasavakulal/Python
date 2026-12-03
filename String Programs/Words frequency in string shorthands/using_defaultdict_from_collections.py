from collections import defaultdict
s = "hello world hello everyone"
res = defaultdict(int)
for word in s.split():
    res[word] += 1
print(dict(res))