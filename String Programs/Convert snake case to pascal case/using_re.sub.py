import re
s = "geeksforgeeks_is_best"
res = re.sub(r"(^|_)([a-z])", lambda m: m.group(2).upper(), s)
print(res)