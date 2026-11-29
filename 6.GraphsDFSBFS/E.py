from sys import setrecursionlimit
setrecursionlimit(100000)

def dfs(s):
    vis[s] = True
    comp.append(s)
    for v in graph[s]:
        if not vis[v]:
            dfs(v)

n, m = map(int, input().split())
graph = {v: [] for v in range(1, n+1)}
for k in range(m):
    i, j = map(int, input().split())
    graph[i].append(j)
    graph[j].append(i)

vis = [False] * (n+1)
res = []
for i in range(1, n+1):
    if not vis[i]:
        comp = []
        dfs(i)
        res.append(comp)

print(len(res))
for i in res:
    print(len(i))
    print(*i)