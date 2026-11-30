import pandas as pd
a = ['a', 'b', 'c', 'd']
b = [3,1,4,2]
df = pd.DataFrame({'a': a, 'b': b})
res = df.sort_values('b')['a'].tolist()
print(res)