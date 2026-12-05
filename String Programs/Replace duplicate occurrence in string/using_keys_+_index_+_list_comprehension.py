s1 = 'Gfg is best . Gfg also has Classes now. Classes help understand better .'
d = {'Gfg': 'It', 'Classes': 'They'}
words = s1.split()
res = ' '.join([
    d.get(word) if word in d and words.index(word) != i else word
    for i, word in enumerate(words)
])
print(res)