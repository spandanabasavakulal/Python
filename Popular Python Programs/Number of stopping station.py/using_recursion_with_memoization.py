from functools import lru_cache

@lru_cache(None)
def count_ways(n, s):
    if s == 0:
        return 1
    if n < s or n <= 0:
        return 0
    return count_ways(n - 1, s) + count_ways(n - 2, s - 1)

n, s = 12, 4
print(count_ways(n, s))