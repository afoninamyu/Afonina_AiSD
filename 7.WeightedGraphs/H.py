def floyd(graph, n):
    dist = [[0] * n for i in range(n)]
    for i in range(n):
        for j in range(n):
            dist[i][j] = graph[i][j]
    for k in range(n):
        for i in range(n):
            for j in range(n):
                if dist[i][k] == 1 and dist[k][j] == 1:
                    dist[i][j] = 1
    return dist
n = int(input())
graph = []
for i in range(n):
    graph.append(list(map(int, input().split())))
dist = floyd(graph, n)
for row in dist:
    print(*row)