x = [[8, 2, 3],
     [4, 1, 9],
     [1, 4, 8]]

res = [[0 for j in range(len(x))] for i in range(len(x[0]))]

for i in range(len(x)):
    for j in range(len(x[0])):
        res[i][j] = x[j][i]
print(res)