a = [10, 20, 30, 40, 50]
flag = any(x == 30 for x in a)
if flag:
    print("Element exists in the list")
else:
    print("Element does not exist")