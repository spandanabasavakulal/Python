lst = [12, 35, 9, 56, 24]
tmp = lst[0]
lst[0] = lst[-1]
lst[-1] = tmp
print(lst)