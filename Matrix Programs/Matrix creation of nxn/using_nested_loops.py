n = 3
m = []
count = 1
for i in range(n):
    row = []
    for j in range(n):
        row.append(count)
        count += 1
    m.append(row)
print(m)