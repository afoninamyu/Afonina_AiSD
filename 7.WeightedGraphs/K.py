import heapq
INF = 10**18
n, e = map(int, input().split())
m = int(input())
graph = {i: {} for i in range(n+1)}
for i in range(m):
    el = list(map(int, input().split()))
    for i in range(1, el[0] * 2 - 1, 2):
        s, tin, f, tout = el[i], el[i+1], el[i+2], el[i+3]
        if f not in graph[s]:
            graph[s][f] = []
        graph[s][f].append((tin, tout))
pq = []
timed = {node: INF for node in graph}
timed[1] = 0
heapq.heappush(pq, (0, 1))
while pq:
    cur_t, cur_s = heapq.heappop(pq)
    if cur_s == e:
        break
    if cur_t > timed[cur_s]:
        continue
    for st, ride in graph[cur_s].items():
        for tin, tout in ride:
            if tin >= cur_t and tout < timed[st]:
                timed[st] = tout
                heapq.heappush(pq, (tout, st))
print(-1 if timed[e] == INF else timed[e])