s = 'hello world'
s = "".join(filter(lambda c: c != 'o', s))
print(s)