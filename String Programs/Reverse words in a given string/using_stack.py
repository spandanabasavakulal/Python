s = 'Python is fun'
words = s.split()
stack = []
for word in words:
    stack.append(word)
res = ""
while stack:
    res += stack.pop() + " "
res = res.strip()
print(res)