import heapq
INF = 10**18
n = int(input())
d, v = map(int, input().split())
r = int(input())
graph = {i: {} for i in range(1, n+1)}
for i in range(r):
    s, tin, f, tout = map(int, input().split())
    if f not in graph[s]:
        graph[s][f] = []
    graph[s][f].append((tin, tout))
pq = []
timed = {node: INF for node in graph}
timed[d] = 0
heapq.heappush(pq, (0, d))
while pq:
    cur_t, cur_d = heapq.heappop(pq)
    if cur_d == v:
        break
    if cur_t > timed[cur_d]:
        continue
    for der, ride in graph[cur_d].items():
        for tin, tout in ride:
            if tin >= cur_t and tout < timed[der]:
                timed[der] = tout
                heapq.heappush(pq, (tout, der))
print(-1 if timed[v] == INF else timed[v])