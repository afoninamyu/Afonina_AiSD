def dfs(s):
    vis.append(s)
    for i in range(n):
        if graph[s][i] == 1 and i not in vis:
            dfs(i)

n, s = map(int, input().split())
s -= 1
graph = [[int(i) for i in input().split()] for i in range(n)]
vis = []
dfs(s)
print(len(vis))