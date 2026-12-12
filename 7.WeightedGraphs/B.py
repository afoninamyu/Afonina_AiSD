import heapq
def dijkstra(graph, s):
    dist = {node: 2009000999 for node in graph}
    dist[s] = 0
    pq = [(0, s)]
    heapq.heapify(pq)
    while pq:
        cur_d, cur_n = heapq.heappop(pq)
        if cur_d > dist[cur_n]:
            continue
        for nei, w in graph[cur_n].items():
            d = cur_d + w
            if d < dist[nei]:
                dist[nei] = d
                heapq.heappush(pq, (d, nei))
    return dist
num = int(input())
for k in range(num):
    n, m = map(int, input().split())
    graph = {i: {} for i in range(n)}
    for i in range(m):
        s, f, w = map(int, input().split())
        graph[s][f] = w
        graph[f][s] = w
    print(*dijkstra(graph, int(input())).values())