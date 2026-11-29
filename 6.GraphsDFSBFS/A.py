n = int(input())
u = [[int(i) for i in input().split()] for i in range(n)]
for i in range(n):
    for j in range(i, n):
        if i == j and u[i][j] == 1:
            print("NO")
            exit()
        if u[i][j] != u[j][i]:
            print("NO")
            exit()
print("YES")