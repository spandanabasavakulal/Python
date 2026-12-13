test_list = [(1, 2), (3, 4, 5), (6,), (7, 8, 9), (10, 11)]
K = 2
res = [tup for tup in test_list if len(tup) != K]
print("Original list:", test_list)
print("After removing tuples of length", K, ":", res)