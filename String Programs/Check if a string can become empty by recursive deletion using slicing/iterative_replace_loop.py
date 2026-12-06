s = "geeksforgeeks"
sub = "geeks"
prev = None
while s != prev:
    prev = s
    s = s.replace(sub, "")
print(s == "")