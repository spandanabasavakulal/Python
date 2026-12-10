a = ['apple', 'banana', 'apple', 'orange', 'banana', 'banana']
freq = {}
for item in a:
    freq[item] = freq.get(item, 0) + 1
print(freq)