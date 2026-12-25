s = "geeksforgeeks"
freq = {}
for ch in s:
    freq[ch] = freq.get(ch, 0) + 1

res = max(freq, key=freq.get)
print(res, freq[res])