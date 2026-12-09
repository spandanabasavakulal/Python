dic = {'India': '0091', 'Australia': '0025', 'Nepal': '00977'}
try:
    print(dic['India'])
    print(dic['USA'])
except KeyError:
    print('Not Found')