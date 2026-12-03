from collections import Counter
s = "hello world hello everyone"
res = Counter([word for word in s.split()])
print(res)