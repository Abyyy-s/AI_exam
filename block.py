from collections import deque

def moves(state):
    n = len(state)
    state = [list(s) for s in state]
    for i in range(n):
        if not state[i]:
            continue
        for j in range(n):
            if i == j:
                continue
            nxt = [s[:] for s in state]
            nxt[j].append(nxt[i].pop())
            yield tuple(tuple(s) for s in nxt)

def bfs(start, goal):
    q = deque([start])
    parent = {start: None}
    while q:
        cur = q.popleft()
        if cur == goal:
            path = []
            while cur is not None:
                path.append(cur)
                cur = parent[cur]
            return list(reversed(path))
        for nxt in moves(cur):
            if nxt not in parent:
                parent[nxt] = cur
                q.append(nxt)
    return None

if __name__ == "__main__":
    # A,B,C are blocks. Each inner tuple is a stack (bottom -> top).
    start = (("A", "B"), ("C",), ())
    goal  = (("A", "B", "C"), (), ())

    path = bfs(start, goal)
    if not path:
        print("No solution.")
    else:
        for step, state in enumerate(path):
            print(f"Step {step}: {state}")
