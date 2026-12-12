n, s, f = map(int, input().split())
s -= 1
f -= 1
graph = []
for i in range(n):
    graph.append(list(map(int, input().split())))
vis = [False] * n
dist = [float("inf")] * n
dist[s] = 0
prev = [-1] * n
for j in range(n):
    min_d = float("inf")
    min_i = -1
    for i in range(n):
        if not vis[i] and dist[i] < min_d:
            min_d = dist[i]
            min_i = i
    if min_i == -1:
        break
    vis[min_i] = True
    for i in range(n):
        if graph[min_i][i] >= 0:
            new_d = dist[min_i] + graph[min_i][i]
            if new_d < dist[i]:
                dist[i] = new_d
                prev[i] = min_i
if dist[f] == float("inf"):
    print(-1)
else:
    curr = f
    ans = [curr + 1]
    while prev[curr] + 1 > 0:
        curr = prev[curr]
        ans.append(curr + 1)
    print(*ans[::-1])