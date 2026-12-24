from sympy import primefactors
import numpy as np

n = 44
f = primefactors(n)
p = np.prod(f)
print(p)