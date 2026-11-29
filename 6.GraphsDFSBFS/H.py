from collections import deque
INF = 10 ** 9

n = int(input())
graph = {i: set() for i in range(n)}
for i in range(n):
    ls = input().split()
    for j in range(n):
        if ls[j] == "1":
            graph[i].add(j)
st, en = map(int, input().split())
st -= 1
en -= 1

dist = [INF] * n
dist[st] = 0
pred = [-1] * n
q = deque([st])
while q:
    node = q.popleft()
    for neighbor in graph[node]:
        if dist[neighbor] > dist[node] + 1:
            dist[neighbor] = dist[node] + 1
            pred[neighbor] = node
            q.append(neighbor)
path = [en+1]
ver = pred[en]
while ver != -1:
    path.append(ver+1)
    ver = pred[ver]
if st == en:
    print(0)
elif dist[en] == INF:
    print(-1)
else:
    print(dist[en])
    print(*path[::-1])