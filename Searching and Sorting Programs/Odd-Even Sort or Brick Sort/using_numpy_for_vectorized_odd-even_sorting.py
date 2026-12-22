import numpy as np

def oddEvenSort_np(arr):
    arr = np.array(arr)
    n = len(arr)
    isSorted = False

    while not isSorted:
        isSorted = True

        # Odd phase
        odd_pairs = arr[1:n-1:2] > arr[2:n:2]
        arr[1:n-1:2][odd_pairs], arr[2:n:2][odd_pairs] = arr[2:n:2][odd_pairs], arr[1:n-1:2][odd_pairs]
        if np.any(odd_pairs):
            isSorted = False

        # Even phase
        even_pairs = arr[0:n-1:2] > arr[1:n:2]
        arr[0:n-1:2][even_pairs], arr[1:n:2][even_pairs] = arr[1:n:2][even_pairs], arr[0:n-1:2][even_pairs]
        if np.any(even_pairs):
            isSorted = False

    return arr.tolist()

arr = [34, 2, 10, -9]
print("Sorted array:", oddEvenSort_np(arr))