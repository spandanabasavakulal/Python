import re
t = [(15, 3), (3, 9), (1, 10), (99,2)]
s = re.sub(r'[\[\]\(\), ]', '', str(t))
res = [int(i) for i in set(s)]
print(res)