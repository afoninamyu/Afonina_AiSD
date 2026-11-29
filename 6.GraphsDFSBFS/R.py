from collections import deque
n, m = map(int, input().split())
field = [list(input().strip()) for i in range(n)]
moves = [(0, 1), (0, -1), (1, 0), (-1, 0)]
ans = 0
for i in range(n):
    for j in range(m):
        if field[i][j] == "#":
            ans += 1
            field[i][j] = "."
            q = deque([(i,j)])
            while q:
                x, y = q.popleft()
                for mx, my in moves:
                    newx, newy = x + mx, y + my
                    if 0 <= newx < n and 0 <= newy < m and field[newx][newy] == "#":
                        field[newx][newy] = "."
                        q.append((newx, newy))
print(ans)