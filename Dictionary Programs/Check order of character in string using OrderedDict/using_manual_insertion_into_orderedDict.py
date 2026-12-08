from collections import OrderedDict
s = 'engineers rock'
p = 'er'
od = OrderedDict()
for ch in s:
    if ch not in od:
        od[ch] = None
ptr = 0
for k in od:
    if k == p[ptr]:
        ptr += 1
    if ptr == len(p):
        print(True)
        break
else:
    print(False)
 