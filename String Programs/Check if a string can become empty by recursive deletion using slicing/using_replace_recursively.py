def fun(s, sub):
    if not s:
        return True
    s1 = s.replace(sub, "")
    if s1 == s:
        return False
    return fun(s1, sub)
s = "geeksforgeeks"
sub = "geeks"
res = fun(s, sub)
print(res)