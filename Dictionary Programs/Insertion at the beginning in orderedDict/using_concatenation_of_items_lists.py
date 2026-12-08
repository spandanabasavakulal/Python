from collections import OrderedDict
d1 = OrderedDict([('a', 1), ('b', 2)])
d2 = OrderedDict([('c', 3)])
res = OrderedDict(list(d2.items()) + list(d1.items()))
print(res)