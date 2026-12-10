d = ["go", "bat", "me", "eat", "goal", "boy", "run"]
ch = ['e', 'o', 'b', 'a', 'm', 'g', 'l']
for w in d:
    if all(w.count(c) <= ch.count(c) for c in set(w)):
        print(w)
      