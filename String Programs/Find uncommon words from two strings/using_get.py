s1 = "Geeks for Geeks"
s2 = "Learning from Geeks for Geeks"
d = {}
for word in (s1 + " " + s2).split():
    d[word] = d.get(word, 0) + 1
res = [word for word in d if d[word] == 1]
print(res)