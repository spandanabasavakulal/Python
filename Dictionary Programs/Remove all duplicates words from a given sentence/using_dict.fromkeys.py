s1 = "Geeks for Geeks"
s2 = s1.split()
s3 = list(dict.fromkeys(s2))
s4 = ' '.join(s3)
print(s4)