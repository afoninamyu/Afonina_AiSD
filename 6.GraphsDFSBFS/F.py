from sys import setrecursionlimit
setrecursionlimit(100000)

def dfs(v):
    global cycle
    color[v] = "g"
    for w in graph[v]:
        if color[w] == "w":
            dfs(w)
        if color[w] == "g":
            cycle = True
    color[v] = "b"

n = int(input())
w = [] * n
for i in range(n):
    w.append(input().split())
graph = {i+1: set() for i in range(n)}
for i in range(n):
    for j in range(n):
        if w[i][j] == "1":
            graph[i+1].add(j+1)

color = ["w"] * (n+1)
cycle = False
for i in range(1, n+1):
    if color[i] == "w":
        dfs(i)
        if cycle:
            print(1)
            break
else:
    print(0)