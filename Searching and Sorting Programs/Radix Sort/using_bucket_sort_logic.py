def radix_sort_bucket(arr):
    max_num = max(arr)
    exp = 1

    while max_num // exp > 0:
        buckets = [[] for _ in range(10)]

        # Distribute numbers into buckets based on current digit
        for num in arr:
            index = (num // exp) % 10
            buckets[index].append(num)

        # Recombine buckets into the main list
        arr = [num for bucket in buckets for num in bucket]

        exp *= 10

    return arr

arr = [170, 45, 75, 90, 802, 24, 2, 66]
print(radix_sort_bucket(arr))