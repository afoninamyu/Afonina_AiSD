n = int(input())
rowed = [[int(i) for i in input().split()] for i in range(n)]
coled = [[rowed[i][j] for i in range(n)] for j in range(n)]
ist = []
sto = []
for i in range(n):
    if sum(coled[i]) == 0:
        ist.append(i+1)
    if sum(rowed[i]) == 0:
            sto.append(i+1)
print(len(ist))
print(*ist)
print(len(sto))
print(*sto)