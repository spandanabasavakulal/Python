A = [[12, 7, 3],
     [4,5,6],
     [7,8,9]]
B = [[5,8,1,2],
     [6,7,3,0],
     [4,5,9,1]]
Bt = list(zip(*B))
r = [[sum(a*b for a, b in zip(row,col)) for col in Bt] for row in A]
for row in r:
    print(row)