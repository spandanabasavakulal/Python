lst = [12, 35, 9, 56, 24]
lst = lst[-1:] + lst[1:-1] + lst[:1]
print(lst)