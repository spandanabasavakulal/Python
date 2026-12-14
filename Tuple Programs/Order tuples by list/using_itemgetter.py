from operator import itemgetter
l1 = [('Gfg', 3), ('best', 9), ('CS', 10), ('Geeks', 2)]
l2 = sorted(l1, key=itemgetter(1))
print(l2)