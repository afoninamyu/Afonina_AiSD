from collections import deque

n = int(input())
x1, y1 = map(int, input().split())
x2, y2 = map(int, input().split())
moves = [(1, 2), (-1, 2), (1, -2), (-1, -2), (2, 1), (-2, 1), (2, -1), (-2, -1)]

vis = [[False] * (n+1) for i in range(n+1)]
vis[x1][y1] = True
pred = [[None] * (n+1) for i in range(n+1)]
q = deque([(x1, y1)])
while q:
    x, y = q.popleft()
    if x == x2 and y == y2:
        break
    for mx, my in moves:
        newx, newy = x + mx, y + my
        if 1 <= newx <= n and 1 <= newy <= n and not vis[newx][newy]:
            vis[newx][newy] = True
            pred[newx][newy] = (x, y)
            q.append((newx, newy))
path = []
ver = (x2, y2)
while ver is not None:
    path.append(ver)
    ver = pred[ver[0]][ver[1]]
print(len(path)-1)
for x, y in path[::-1]:
    print(x, y)