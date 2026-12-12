def floyd(graph, n):
    dist = [[float("inf")] * n for i in range(n)]
    for i in range(n):
        for j in range(n):
            dist[i][j] = graph[i][j]
            if i == j:
                dist[i][j] = 0
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][j] > dist[i][k] + dist[k][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist
n = int(input())
graph = []
for i in range(n):
    graph.append(list(map(int, input().split())))
dist = floyd(graph, n)
ans = float("inf")
for s in range(n):
    for f in range(n):
        if dist[s][f] < 0 and s == f:
            print(-1)
            exit()
        if dist[s][f] < ans and s != f:
            ans = dist[s][f]
print(ans)