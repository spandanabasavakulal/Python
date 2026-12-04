import re
a = 'Hello, how are you'
b = re.split(r'\s+', a)
c = '-'.join(b)
print(b)
print(c)