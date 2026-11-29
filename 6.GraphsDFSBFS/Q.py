from collections import deque
n, m = map(int, input().split())
field = [[int(i) for i in input().split()] for i in range(n)]
moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]
dist = [[-1] * (m) for i in range(n)]
dist[0][0] = 0
q = deque([(0, 0)])
ans = -1
while q:
    x, y = q.popleft()
    for mx, my in moves:
        newx, newy = x, y
        while 0 <= newx + mx < n and 0 <= newy + my < m and field[newx + mx][newy + my] != 1:
            newx += mx
            newy += my
            if field[newx][newy] == 2:
                ans = dist[x][y] + 1
                break
        if ans != -1:
            break
        if dist[newx][newy] == -1:
            dist[newx][newy] = dist[x][y] + 1
            q.append((newx, newy))
print(ans)