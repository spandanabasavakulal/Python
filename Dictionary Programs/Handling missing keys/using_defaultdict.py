from collections import defaultdict
dic = defaultdict(lambda: 'Key Not found')
dic['a'] = 1
dic['b'] = 2
print(dic['a'])
print(dic['c'])