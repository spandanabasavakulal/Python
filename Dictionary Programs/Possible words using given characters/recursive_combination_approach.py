d = ["go", "bat", "me", "eat", "goal", "boy", "run"]
ch = ['e', 'o', 'b', 'a', 'm', 'g', 'l']
def fun(chars, word = ''):
    if word in d:
        print(word)
    for c in chars:
        n1 = chars.copy()
        n1.remove(c)
        fun(n1, word + c)
fun(ch)
    