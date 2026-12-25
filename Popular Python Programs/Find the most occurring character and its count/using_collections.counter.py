from collections import Counter
s = "geeksforgeeks"
count = Counter(s)
res = count.most_common(1)[0]
print(res)