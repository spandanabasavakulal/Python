from collections import Counter
s = "hello world"
max_char = max(set(s), key=Counter(s).get)
print(max_char)