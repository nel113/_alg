def solve_maze_dfs(maze, start, end):
    rows, cols = len(maze), len(maze[0])
    path = []
    visited = set()

    def dfs(r, c):
        if (r, c) == end:
            path.append((r, c))
            return True
        # Check boundaries, walls (1), and if already visited
        if r < 0 or r >= rows or c < 0 or c >= cols or maze[r][c] == 1 or (r, c) in visited:
            return False
        
        visited.add((r, c))
        path.append((r, c))

        # Explore neighbors: Down, Right, Up, Left
        for dr, dc in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            if dfs(r + dr, c + dc):
                return True
        
        # Backtrack if no path is found from this cell
        path.pop()
        return False

    if dfs(start[0], start[1]):
        return path
    return None

if __name__ == "__main__":
    # 0 = open path, 1 = wall
    maze = [
        [0, 1, 0, 0, 0],
        [0, 1, 0, 1, 0],
        [0, 0, 0, 1, 0],
        [1, 1, 1, 1, 0],
        [0, 0, 0, 0, 0]
    ]
    start = (0, 0)
    end = (4, 4)
    result = solve_maze_dfs(maze, start, end)
    print("Rat in a Maze (DFS) Path:", result)
