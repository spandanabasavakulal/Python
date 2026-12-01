A = [[12, 7, 3],
     [4,5,6],
     [7,8,9]]
B = [[5,8,1,2],
     [6,7,3,0],
     [4,5,9,1]]
r = [[0]*len(B[0]) for _ in range(len(A))]
for i in range(len(A)):
    for j in range(len(B[0])):
        for k in range(len(B)):
            r[i][j] += A[i][k] * B[k][j]
for row in r:
    print(row)