from collections import OrderedDict
d = {'monday': 10, 'tuesday': 9, 'wednesday': 15}
res = OrderedDict(sorted(d.items(), key=lambda item: item[1]))
print(res)