from collections import OrderedDict
d = OrderedDict([('a', 1), ('b', 2)])
n1 = OrderedDict()
n1.update({'c': 3})
n1.move_to_end('c', last=False)
while d:
    n1.update({d.popitem(last=False)})
print(n1)