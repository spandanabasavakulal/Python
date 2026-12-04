s = "hello world"
max_char = ''
max_count = 0
for char in set(s):
    count = s.count(char)
    if count > max_count:
        max_count = count
        max_char = char
print(max_char)