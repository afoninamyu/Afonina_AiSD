n = int(input())
par = list(map(int, input().split()))
kids = [[] for i in range(n+1)]
for i in range(n):
    if par[i] == 0:
        root = i+1
    else:
        kids[par[i]].append(i+1)

tin = [0] * (n+1)
tout = [0] * (n+1)
timer = 0
stack = [(root, 0)]
while stack:
    v, vis = stack.pop()
    if vis == 0:
        timer += 1
        tin[v] = timer
        stack.append((v, 1))
        for k in reversed(kids[v]):
            stack.append((k, 0))
    else:
        timer += 1
        tout[v] = timer

m = int(input())
for k in range(m):
    i, j = map(int, input().split())
    if tin[i] <= tin[j] and tout[j] <= tout[i]:
        print(1)
    else:
        print(0)