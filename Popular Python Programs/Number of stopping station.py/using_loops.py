n, s = 12, 4
num = 1
den = 1

# numerator: (n - s + 1) * (n - s) * ... till (n - 2*s + 2)
for i in range(n - s + 1, n - 2 * s + 1, -1):
    num *= i

# denominator: s!
for j in range(1, s + 1):
    den *= j

if (n - s + 1) >= s:
    print(int(num / den))
else:
    print("Not Possible")