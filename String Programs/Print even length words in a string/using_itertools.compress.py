from itertools import compress
s = "Python is fun language"
words = s.split()
selectors = [len(w) % 2 == 0 for w in words]
res = " ".join(compress(words, selectors))
print(res)