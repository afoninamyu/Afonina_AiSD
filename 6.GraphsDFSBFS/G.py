from sys import setrecursionlimit
setrecursionlimit(100000)

def dfs(s):
    vis[s] = True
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
dfs(1)
if vis.count(False) == 1 and m == n - 1:
    print("YES")
else:
    print("NO")