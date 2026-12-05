s = 'My Profile: https://www.geeksforgeeks.org/404.html/ in the portal of https://www.geeksforgeeks.org/'
x = s.split()
res = []
for i in x:
    if i.startswith("https:") or i.startswith("https:"):
        res.append(i)
print("Urls: ", res)