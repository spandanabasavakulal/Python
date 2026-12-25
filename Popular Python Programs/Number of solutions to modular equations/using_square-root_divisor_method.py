A = 26
B = 2

# When A and B are equal → Infinite solutions
if A == B:
    print("For A =", A, "and B =", B, ", X can take infinitely many values greater than", A)

# When A is less than B → No solution possible
elif A < B:
    print("For A =", A, "and B =", B, ", X cannot take any value")

# When A is greater than B
else:
    count = 0
    diff = A - B
    sqrt_diff = int(diff ** 0.5)

    for i in range(1, sqrt_diff + 1):
        if diff % i == 0:
            if i > B:
                count += 1
            if diff // i != i and diff // i > B:
                count += 1

    print("For A =", A, "and B =", B, ", X can take", count, "values")