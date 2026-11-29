def dfs(s):
    vis[s] = True
    for v in graph[s]:
        if not vis[v]:
            res.append((s, v))
            dfs(v)

n, m = map(int, input().split())
graph = {v: [] for v in range(1, n+1)}
for k in range(m):
    i, j = map(int, input().split())
    graph[i].append(j)
    graph[j].append(i)

vis = [False] * (n+1)
res = []
dfs(1)
for i, j in res:
    print(i, j)