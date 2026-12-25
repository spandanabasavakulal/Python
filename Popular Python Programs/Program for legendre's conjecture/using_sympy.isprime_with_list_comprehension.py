import sympy
n = 10
primes = [i for i in range(n*n, (n+1)*(n+1)) if sympy.isprime(i)]
print("Primes in the range", n*n, "and", (n+1)*(n+1), "are:")
for p in primes:
    print(p)