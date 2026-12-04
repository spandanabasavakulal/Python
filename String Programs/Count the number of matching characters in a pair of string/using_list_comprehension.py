s1 = "apple"
s2 = "grape"
res = len([c for c in set(s1.lower()) if c in set(s2.lower())])
print(res)