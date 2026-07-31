x = [[6, 8, 7],
    [1, 3, 9],
    [7, 9, 6]]

answer = 0

for i in range(len(x)):
    for j in range(len(x[0])):
        answer = answer + x[j][i]
    print(answer, end=" ")
    answer = 0