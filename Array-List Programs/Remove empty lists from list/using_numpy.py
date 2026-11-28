import numpy as np
a = [[1,2], [], [3,4], [], [5]]
arr = np.array(a, dtype=object)
res = arr[[len(x) > 0 for x in arr]].tolist()
print(res)