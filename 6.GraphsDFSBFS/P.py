from collections import deque
n, m = map(int, input().split())
field = [[int(i) for i in input().split()] for i in range(n)]
moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]
dist = [[-1] * (m) for i in range(n)]
dist[0][0] = 0
q = deque([(0, 0)])
while q:
    x, y = q.popleft()
    for mx, my in moves:
        newx, newy = x + mx, y + my
        if 0 <= newx < n and 0 <= newy < m and field[newx][newy] == 0 and dist[newx][newy] == -1:
            dist[newx][newy] = dist[x][y] + 1
            q.append((newx, newy))
print(dist[n-1][m-1])