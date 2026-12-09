from collections import OrderedDict
s = "geeksforgeeks"
k = 3
freq = OrderedDict()
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1
res = [ch for ch, cnt in freq.items() if cnt == 1]
print(res[k-1] if k <= len(res) else None)
