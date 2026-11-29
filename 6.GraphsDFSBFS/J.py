n, m = map(int, input().split())
edges = []
for k in range(m):
    i, j = map(int, input().split())
    edges.append((i, j))
per = list(map(int, input().split()))
res = [-1] * (n+1)
for i in range(n):
    res[per[i]] = i

flag = True
for i, j in edges:
    if res[i] > res[j]:
        flag = False
        print("NO")
        break
else:
    print("YES")