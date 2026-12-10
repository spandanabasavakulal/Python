from urllib.request import urlopen
url = "https://www.puzzlers.org/pub/wordlists/unixdict.txt"
with urlopen(url) as fd:
    c1 = fd.read().decode("utf-8").split()[16:]
for word in c1:
    if len(word) < 3:
        continue
    if all(ord(word[i])<= ord(word[i+1]) for i in range(len(word)-1)):
           print(f"{word}: Word is ordered")