import re
s1 = 'Gfg is best . Gfg also has Classes now. Classes help understand better .'
d = {'Gfg': 'It', 'Classes': 'They'}
pattern = r'\b(' + '|'.join(re.escape(k) for k in d.keys()) + r')\b'
seen = set()
def fun(m):
    word = m.group(1)
    if word in seen:
        return d[word]
    seen.add(word)
    return word
res = re.sub(pattern, fun, s1)
print(res)