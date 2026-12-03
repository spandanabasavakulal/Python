s = "hello world hello everyone"
res = {}
for word in s.split():
    res[word] = res.get(word, 0) + 1
print(res)