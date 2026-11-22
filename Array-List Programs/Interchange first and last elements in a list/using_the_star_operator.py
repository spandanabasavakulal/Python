lst = [12, 35, 9, 56, 24]
a, *mid, b = lst
lst = [b, *mid, a]
print(lst)