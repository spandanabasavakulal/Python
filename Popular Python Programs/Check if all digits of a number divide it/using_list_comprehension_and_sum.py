n = 128
digits = [int(d) for d in str(n)]
res = [d for d in digits if d != 0 and n % d == 0]

if len(res) == len(digits):
    print("Yes")
else:
    print("No")