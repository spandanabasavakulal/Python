import re
s = "1010000111"
if re.fullmatch('[01]+', s):
    print("Yes")
else:
    print("No")