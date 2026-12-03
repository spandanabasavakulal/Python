import string
s = 'geeksforgeeks_is_best'
res = string.capwords(s.replace('_', ' '))
print(res)