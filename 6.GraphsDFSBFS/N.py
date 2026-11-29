from sys import setrecursionlimit
setrecursionlimit(100000)

def dfs(v):
    global cycles
    color[v] = "g"
    nei = graph[v]
    if color[nei] == "w":
        dfs(nei)
    if color[nei] == "g":
        cycles +=1
    color[v] = "b"

n = int(input())
graph = [0] * (n+1)
for i in range(1, n+1):
    graph[i] = int(input())

color = ["w"] * (n+1)
cycles = 0
for i in range(1, n+1):
    if color[i] == "w":
        dfs(i)
print(cycles)