def gcd(a, b):
    if a == 0:
        return b
    return gcd(b % a, a)

a, b = 10, 15
print("GCD is", gcd(a, b))