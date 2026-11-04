# Search Algorithms Homework

This is a Python project designed for VS Code, containing implementations of various classic search algorithms.

## How to Run
You can easily open this folder in your own local VS Code and run any of the files directly:
`python <filename>.py`

## Included Files and Explanations

### 1. `rat_maze.py` - Rat in a Maze (DFS)
* **Method**: Depth-First Search (DFS)
* **Description**: Uses a recursive approach to explore the maze deeply. If it hits a wall or a dead end, it triggers a "Backtrack" until it finds the exit. This is ideal for finding any viable path through a maze.

### 2. `wolf_goat_cabbage.py` - Wolf, Goat, and Cabbage River Crossing (BFS)
* **Method**: Breadth-First Search (BFS)
* **Description**: Translates the states of the farmer, wolf, goat, and cabbage into graph nodes. It uses BFS to guarantee finding the **shortest possible sequence** of moves to cross the river. The `is_valid` function filters out illegal states (e.g., leaving the wolf and goat alone).

### 3. `eight_queens.py` - Eight Queens Puzzle (DFS)
* **Method**: Depth-First Search (DFS / Backtracking)
* **Description**: Uses a 1D array to track the column index of the queen placed in each row. It tries placing queens row by row. If a conflict occurs, it backtracks. This successfully finds all 92 valid configurations for an 8x8 board.

### 4. `npc_astar.py` - NPC Pathfinding to Player (A*)
* **Method**: A-Star Search (A*)
* **Description**: Combines the shortest-path guarantee of BFS with a heuristic-guided approach (Greedy Search). This implementation uses the **Manhattan Distance** as its heuristic to quickly and efficiently guide the NPC around obstacles to the target.

### 5. `ic_routing.py` - IC Circuit Routing (Lee Algorithm)
* **Method**: Lee Algorithm (Based on BFS)
* **Description**: The classic routing algorithm used in Electronic Design Automation (EDA). The underlying logic is BFS, which guarantees finding the shortest Manhattan distance path between two pins on a grid while avoiding placed hardware blocks (obstacles).
