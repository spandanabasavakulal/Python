test_list = [(1, 2), (3, 4, 5), (6,), (7, 8, 9), (10, 11)]
K = 2
res = list(filter(lambda tup: len(tup) != K, test_list))
print("Original list: ", test_list)
print("Afetr removing tupls of length", K, ":", res)