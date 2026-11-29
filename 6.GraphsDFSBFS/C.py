n, m = map(int, input().split())
a = [[0 for i in range(n)] for j in range(n)]
for i in range(m):
    edge = list(map(int, input().split()))
    a[edge[0] - 1][edge[1] - 1] = 1
    a[edge[1] - 1][edge[0] - 1] = 1
res = 0
for i in range(n):
    res += sum(a[i])
if res == n**2 - n:
    print("YES")
else:
    print("NO")