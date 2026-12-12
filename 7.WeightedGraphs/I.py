INF = float("inf")
n, m = map(int, input().split())
dist = [[INF] * n for i in range(n)]
for i in range(n):
    dist[i][i] = 0
for i in range(m):
    s, e, l = map(int, input().split())
    s -= 1
    e -= 1
    if l < dist[s][e]:
        dist[s][e] = l
        dist[e][s] = l
for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][j] > dist[i][k] + dist[k][j]:
                dist[i][j] = dist[i][k] + dist[k][j]
ans = 0
res = INF
for i in range(n):
    mx = max(dist[i])
    if mx < res:
        res = mx
        ans = i
print(ans+1)