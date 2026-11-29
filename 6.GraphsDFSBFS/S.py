from collections import deque
d = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7}
r, g = input().split()
x1 = d[r[0]]
y1 = int(r[1]) - 1
x2 = d[g[0]]
y2 = int(g[1]) - 1

moves = [(1, 2), (-1, 2), (1, -2), (-1, -2), (2, 1), (-2, 1), (2, -1), (-2, -1)]
dist = [[[[-1] * 8 for i in range(8)] for j in range(8)] for k in range(8)]
dist[x1][y1][x2][y2] = 0
q = deque([(x1, y1, x2, y2)])
ans = -1
while q:
    rx, ry, gx, gy = q.popleft()
    if rx == gx and ry == gy:
        ans = dist[rx][ry][gx][gy]
        break
    for ax, ay in moves:
        arx, ary = rx + ax, ry + ay
        if not (0 <= arx <= 7 and 0 <= ary <= 7):
            continue
        for bx, by in moves:
            bgx, bgy = gx + bx, gy + by
            if 0 <= bgx <= 7 and 0 <= bgy <= 7 and dist[arx][ary][bgx][bgy] == -1:
                dist[arx][ary][bgx][bgy] = dist[rx][ry][gx][gy] + 1
                q.append((arx, ary, bgx, bgy))
print(ans)