a = [[1,2],
     [2,3]]

b = [[2,3],
     [4,5]]

c = [[0,0],
     [0,0]]

for i in range(len(a)):
    for j in range(len(a[0])):
        c[i][j] = a[i][j] * b[i][j]

for row in c:
    print(row)