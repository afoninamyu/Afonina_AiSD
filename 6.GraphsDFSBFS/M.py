from collections import deque
n, m = map(int, input().split())
graph = {v: [] for v in range(1, n+1)}
for k in range(m):
    i, j = map(int, input().split())
    graph[i].append(j)
    graph[j].append(i)

color = [0] * (n+1)
flag = True
for i in range(1, n+1):
    if color[i] != 0:
        continue
    color[i] = 1
    q = deque([i])
    while q:
        v = q.popleft()
        for nei in graph[v]:
            if color[nei] == 0:
                color[nei] = 1 if color[v] == 2 else 2
                q.append(nei)
            elif color[v] == color[nei]:
                flag = False
                break
    if not flag:
        break
if flag:
    print("YES")
    res = []
    for i in range(1, n+1):
        if color[i] == 1:
            res.append(i)
    print(*res)
else:
    print("NO")