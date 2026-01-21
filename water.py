from collections import deque

def bfs():
    capacityA, capacityB = 4, 3
    start = (0, 0)
    goal = 2

    queue = deque([(start, [])])
    visited = set()

    while queue:
        (a, b), path = queue.popleft()

        if a == goal:
            return path + [(a, b)]

        if (a, b) in visited:
            continue

        visited.add((a, b))

        states = [
            (capacityA, b),
            (a, capacityB),
            (0, b),
            (a, 0),
            (a - min(a, capacityB - b), b + min(a, capacityB - b)),
            (a + min(b, capacityA - a), b - min(b, capacityA - a))
        ]

        for state in states:
            if state not in visited:
                queue.append((state, path + [(a, b)]))

solution = bfs()
for step in solution:
    print(step)
