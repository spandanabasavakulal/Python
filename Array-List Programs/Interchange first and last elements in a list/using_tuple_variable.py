lst = [12, 35, 9, 56, 24]
pair = lst[-1], lst[0]
lst[0], lst[-1] = pair
print(lst)