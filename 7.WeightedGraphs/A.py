import heapq
INF = 10**6
n, s, f = map(int, input().split())
graph = {i: {} for i in range(1, n+1)}
for i in range(1, n+1):
    weights = list(map(int, input().split()))
    for j, w in enumerate(weights):
        if w != -1:
            graph[i][j+1] = w
pq = []
dist = {node: INF for node in graph}
dist[s] = 0
heapq.heappush(pq, (0, s))
while pq:
    cur_d, cur_n = heapq.heappop(pq)
    if cur_n == f:
        break
    if cur_d > dist[cur_n]:
        continue
    for nei, w in graph[cur_n].items():
        d = cur_d + w
        if d < dist[nei]:
            dist[nei] = d
            heapq.heappush(pq, (d, nei))
print(-1 if dist[f] == INF else dist[f])