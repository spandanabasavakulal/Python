import pandas as pd
s = "20/01/2020"
res = pd.to_datetime(s, format="%d/%m/%Y").timestamp()
print(res)