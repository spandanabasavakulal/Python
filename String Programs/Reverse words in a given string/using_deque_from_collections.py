from collections import deque
s = 'Python is fun'
words = deque(s.split())
res = ""
while words:
    res += words.pop() + " "
res = res.strip()
print(res)