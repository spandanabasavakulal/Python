import re
s = 'geeksforgeeks'
if re.search(r'(?=.*a)(?=.*e)(?=.*i)(?=.*o)(?=.*u)', s.lower()):
    print("True")
else:
    print("False")