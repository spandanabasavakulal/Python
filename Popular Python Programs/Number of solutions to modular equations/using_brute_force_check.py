A = 26
B = 2

if A == B:
    print("For A =", A, "and B =", B, ", X can take infinitely many values greater than", A)

elif A < B:
    print("For A =", A, "and B =", B, ", X cannot take any value")

else:
    count = 0
    for X in range(B + 1, A + 1):
        if A % X == B:
            count += 1

    print("For A =", A, "and B =", B, ", X can take", count, "values")