n = 128
digits = list(map(int, str(n)))
count = 0

for d in digits:
    if d != 0 and n % d == 0:
        count += 1

if count == len(digits):
    print("Yes")
else:
    print("No")