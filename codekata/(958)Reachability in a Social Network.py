n = int(input())
graph = {int(input()): [] for _ in range(n)}
e = int(input())
for _ in range(e):
    u, v = map(int, input().split())
    if u in graph:
        graph[u].append(v)
start = int(input())
target = int(input())
visited = set([start])
queue = [start]
while queue:
    curr = queue.pop(0)
    if curr == target:
        print(1)
        break
    for neighbor in graph.get(curr, []):
        if neighbor not in visited:
            visited.add(neighbor)
            queue.append(neighbor)
else:
    print(0)