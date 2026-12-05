s1 = "Geeks for Geeks"
s2 = "Learning from Geeks for Geeks"
set1 = set(s1.split())
set2 = set(s2.split())
res = list(set1 ^ set2)
print(res)