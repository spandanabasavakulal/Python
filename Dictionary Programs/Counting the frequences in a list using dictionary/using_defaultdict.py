from collections import defaultdict
a = ['apple', 'banana', 'apple', 'orange', 'banana', 'banana']
freq = defaultdict(int)
for item in a:
    freq[item] += 1
print(dict(freq))