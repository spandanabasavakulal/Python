def join_tup(t, i):
    if i == len(t) - 1:
        return t
    elif t[i][0] == t[i + 1][0]:
        t[i] += t[i+1][1:]
        t.pop(i+1)
        return join_tup(t, i)
    else:
        return join_tup(t, i+1)
t = [(5, 6), (5, 7), (6, 8), (6, 10), (7, 13)]
res = join_tup(t, 0)
print(res)