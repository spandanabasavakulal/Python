n = 128
if all(int(d) != 0 and n % int(d) == 0 for d in str(n)):
    print("Yes")
else:
    print("No")