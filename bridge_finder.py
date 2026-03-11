#!/usr/bin/env python3
"""Bridge and articulation point finder in graphs — zero dependencies."""

def find_bridges(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v); adj[v].append(u)
    disc = [-1]*n; low = [-1]*n; bridges = []; timer = [0]
    def dfs(u, parent):
        disc[u] = low[u] = timer[0]; timer[0] += 1
        for v in adj[u]:
            if disc[v] == -1:
                dfs(v, u)
                low[u] = min(low[u], low[v])
                if low[v] > disc[u]: bridges.append((u, v))
            elif v != parent:
                low[u] = min(low[u], disc[v])
    for i in range(n):
        if disc[i] == -1: dfs(i, -1)
    return bridges

def find_articulation_points(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v); adj[v].append(u)
    disc = [-1]*n; low = [-1]*n; ap = set(); timer = [0]
    def dfs(u, parent):
        disc[u] = low[u] = timer[0]; timer[0] += 1; children = 0
        for v in adj[u]:
            if disc[v] == -1:
                children += 1; dfs(v, u)
                low[u] = min(low[u], low[v])
                if parent == -1 and children > 1: ap.add(u)
                if parent != -1 and low[v] >= disc[u]: ap.add(u)
            elif v != parent:
                low[u] = min(low[u], disc[v])
    for i in range(n):
        if disc[i] == -1: dfs(i, -1)
    return ap

def test():
    # Graph: 0-1-2-3, 0-2 (cycle), 3-4 (bridge)
    edges = [(0,1),(1,2),(2,0),(2,3),(3,4)]
    bridges = find_bridges(5, edges)
    bridge_set = {tuple(sorted(b)) for b in bridges}
    assert (2,3) in bridge_set, f"(2,3) should be bridge: {bridges}"
    assert (3,4) in bridge_set, f"(3,4) should be bridge: {bridges}"
    assert len(bridges) == 2
    aps = find_articulation_points(5, edges)
    assert 2 in aps and 3 in aps, f"APs: {aps}"
    print(f"Bridges: {bridges}")
    print(f"Articulation points: {aps}")
    print("All tests passed!")

if __name__ == "__main__":
    test()
