def floyd(graph, n):
    dist = [[float("inf")] * n for i in range(n)]
    for i in range(n):
        for j in range(n):
            if graph[i][j] != -1:
                dist[i][j] = graph[i][j]
            if i == j:
                dist[i][j] = 0
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][j] > dist[i][k] + dist[k][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist
n, s, f = map(int, input().split())
s -= 1
f -= 1
graph = []
for i in range(n):
    graph.append(list(map(int, input().split())))
dist = floyd(graph, n)
ans = dist[s][f]
print(-1 if ans == float("inf") else ans)