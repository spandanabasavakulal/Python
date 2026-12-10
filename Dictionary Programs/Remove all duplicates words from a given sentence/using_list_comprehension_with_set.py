s1 = "Geeks for Geeks"
a = s1.split()
seen = set()
res = [word for word in a if not (word in seen or seen.add(word))]
s2 = ' '.join(res)
print(s2)