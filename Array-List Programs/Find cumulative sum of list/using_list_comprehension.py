l = [1,2,3,4]
res = [sum(l[:i+1]) for i in range(len(l))]
print(res)