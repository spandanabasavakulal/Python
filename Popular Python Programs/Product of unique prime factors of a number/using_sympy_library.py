from sympy import primefactors
import math
n = 44
f = primefactors(n)
p = math.prod(f)
print(p)