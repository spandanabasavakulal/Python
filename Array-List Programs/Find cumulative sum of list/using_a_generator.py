def cum_sum(lst):
    s = 0
    for i in lst:
        s += i
        yield s
l = [1,2,3,4]
s1 = list(cum_sum(l))
print(s1)