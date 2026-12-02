import re
s = 'hello world'
s = re.sub('[aeiou]', '', s)
print(s)