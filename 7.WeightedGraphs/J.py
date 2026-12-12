import heapq
INF = float("inf")
n, m = map(int, input().split())
graph = [[] for i in range(n+1)]
for i in range(m):
    s, f, w = map(int, input().split())
    graph[s].append((f, w))
    graph[f].append((s,w))
a, b = map(int, input().split())
dist = [INF] * (n+1)
dist[a] = 0
pq = [(0, a)]
heapq.heapify(pq)
while pq:
    cur_d, cur_n = heapq.heappop(pq)
    if cur_n == b:
        break
    if cur_d > dist[cur_n]:
        continue
    for nei, w in graph[cur_n]:
        d = cur_d + w
        if d < dist[nei]:
            dist[nei] = d
            heapq.heappush(pq, (d, nei))
print(-1 if dist[b] == float("inf") else dist[b])