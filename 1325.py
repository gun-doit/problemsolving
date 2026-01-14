# 2026-01-14
# 1325 : Silver I
# 효율적인 해킹
from collections import deque

# 입력
N, M = map(int, input().split())
dependencies = [[] for _ in range(N + 1)]

for _ in range(M):
    a, b = map(int, input().split())
    dependencies[b].append(a)

com = [0] * (N + 1)
def bfs(node):
    q = deque()
    q.append(node)
    visited = [False] * (N + 1)
    visited[node] = True
    count = 1

    while q:
        current = q.popleft()
        for neighbor in dependencies[current]:
            if not visited[neighbor]:
                visited[neighbor] = True
                count += 1
                q.append(neighbor)
    return count

for i in range(1, N + 1):
    com[i] = bfs(i)
    
print(' '.join(str(i) for i in range(1, N + 1) if com[i] == max(com)))