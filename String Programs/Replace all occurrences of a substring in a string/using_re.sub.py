import re
s = "python java python html python"
res = re.sub("python", "c++", s)
print(res)