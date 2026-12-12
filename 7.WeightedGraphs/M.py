import heapq
def good(n, num, graph):
    mass = 3000 * 1000 + 100 * num
    pq = []
    timed = [1441] * (n+1)
    timed[1] = 0
    heapq.heappush(pq, (0, 1))
    while pq:
        cur_t, cur_p = heapq.heappop(pq)
        if cur_p == n:
            return True
        if cur_t > timed[cur_p]:
            continue
        for p, t, w in graph[cur_p]:
            new_t = cur_t + t
            if w >= mass and new_t < timed[p]:
                timed[p] = new_t
                heapq.heappush(pq, (new_t, p))
    return False

n, d = map(int, input().split())
if n == 1:
    print(10000000)
    exit()

graph = [[] for i in range(n+1)]
max_w = 0
for i in range(d):
    s, f, t, w = map(int, input().split())
    graph[s].append((f, t, w))
    graph[f].append((s, t, w))
    if w > max_w:
        max_w = w

l = 0
r = max(1, (max_w - 3000 * 1000)//100 + 1)
while r - l > 1:
    m = (l + r) // 2
    if good(n, m, graph):
        l = m
    else:
        r = m
print(l)