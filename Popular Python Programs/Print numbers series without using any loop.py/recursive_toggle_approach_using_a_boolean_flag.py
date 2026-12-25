def print_number(N, original, K, flag):
    print(N, end=" ")

    if N <= 0:
        flag = not flag

    if N == original and not flag:
        return

    if flag:
        print_number(N - K, original, K, flag)
    else:
        print_number(N + K, original, K, flag)

N = 20
K = 6
print_number(N, N, K, True)