s = "Geeksforgeeks"
res = min(s, key=lambda char: s.count(char))
print(str(res))