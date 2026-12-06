def fun(s, sub):
    if not s:
        return True
    ind = s.find(sub)
    if ind != -1:
        s1 = s[:ind] + s[ind + len(sub):]
        return fun(s1, sub)
    return False
s = "geeksforgeeks"
sub = "geeks"
res = fun(s, sub)
print(res)