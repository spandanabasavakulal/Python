a = [5, -3, 7, -1, 2, -9, 4]
negatives = [num for num in map(lambda x: x if x < 0 else None, a)if num is not None]
print(negatives)