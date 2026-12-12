import heapq
INF = 10**18
n = int(input())
cost = list(map(int, input().split()))
m = int(input())
graph = {i: {} for i in range(1, n+1)}
for i in range(m):
    s, f = map(int, input().split())
    graph[s][f] = cost[s-1]
    graph[f][s] = cost[f-1]
pq = []
dist = {node: INF for node in graph}
dist[1] = 0
heapq.heappush(pq, (0, 1))
while pq:
    cur_d, cur_n = heapq.heappop(pq)
    if cur_n == n:
        break
    if cur_d > dist[cur_n]:
        continue
    for nei, w in graph[cur_n].items():
        d = cur_d + w
        if d < dist[nei]:
            dist[nei] = d
            heapq.heappush(pq, (d, nei))
print(-1 if dist[n] == INF else dist[n])