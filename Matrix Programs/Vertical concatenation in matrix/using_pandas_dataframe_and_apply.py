import pandas as pd
t1 = [['Gfg', 'good'], ['is', 'for'], ['Beast']]
df = pd.DataFrame(t1)
res = df.fillna('').apply(''.join)
print(list(res))