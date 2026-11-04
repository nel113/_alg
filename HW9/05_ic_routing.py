from collections import deque

def lee_algorithm_routing(grid, start, end):
    # A variation of Breadth-First Search (BFS) commonly used in Integrated Circuit (IC) routing
    rows, cols = len(grid), len(grid[0])
    queue = deque([start])
    
    # Distance map and parent tracking for path reconstruction
    dist = {start: 0}
    parent = {}
    
    while queue:
        current = queue.popleft()
        if current == end:
            break
            
        r, c = current
        for dr, dc in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
            nr, nc = r + dr, c + dc
            neighbor = (nr, nc)
            
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 0:
                if neighbor not in dist:
                    dist[neighbor] = dist[current] + 1
                    parent[neighbor] = current
                    queue.append(neighbor)
                    
    if end not in dist:
        return None
        
    # Backtrack to find the shortest path
    path = []
    curr = end
    while curr != start:
        path.append(curr)
        curr = parent[curr]
    path.append(start)
    return path[::-1]

if __name__ == "__main__":
    # 0 = available routing track, 1 = obstacle/existing macro
    grid = [
        [0, 0, 1, 0, 0],
        [0, 0, 1, 0, 0],
        [0, 0, 0, 0, 0],
        [0, 1, 1, 1, 0],
        [0, 0, 0, 0, 0]
    ]
    start = (0, 0)
    end = (4, 4)
    print("IC Routing Path (Lee Algorithm):", lee_algorithm_routing(grid, start, end))
