s = "geeksforgeeks"
res = "".join([char for i, char in enumerate(s) if char not in s[:i]])
print(res)