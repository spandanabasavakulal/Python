from collections import OrderedDict
d = OrderedDict([('a', 1), ('b', 2)])
d.update({'c': 3})
d.move_to_end('c', last=False)
print(d)