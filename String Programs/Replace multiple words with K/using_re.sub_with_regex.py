import re
s = 'Geeksforgeeks is best for geeks and CS'
li = ["best", "CS", "for"]
k = "gfg"
res = re.sub("|".join(sorted(li, key=len, reverse=True)), k, s)
print(res)