import numpy as np
d = {'alex': 10, 'ben': 9, 'clara': 15, 'diana': 2, 'eva': 32}
k = list(d.keys())
v = list(d.values())
idx = np.argsort(k)
res = {k[i]: v[i] for i in idx}
print(res)