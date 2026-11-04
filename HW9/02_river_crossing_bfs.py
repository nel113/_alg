from collections import deque

def solve_wgc_bfs():
    # State represents (farmer, wolf, goat, cabbage) 
    # True means they are on the starting side, False means they are on the opposite side.
    start_state = (True, True, True, True)
    end_state = (False, False, False, False)
    
    def is_valid(state):
        f, w, g, c = state
        # Wolf eats goat if farmer is not present
        if w == g and f != w: return False
        # Goat eats cabbage if farmer is not present
        if g == c and f != g: return False
        return True

    queue = deque([(start_state, [])])
    visited = set([start_state])

    while queue:
        current, path = queue.popleft()
        if current == end_state:
            return path + [current]
        
        f, w, g, c = current
        
        # Possible moves: farmer moves alone (0), with wolf (1), with goat (2), with cabbage (3)
        moves = [
            (not f, w, g, c),         # Farmer alone
            (not f, not w, g, c) if f == w else None, # Farmer + Wolf
            (not f, w, not g, c) if f == g else None, # Farmer + Goat
            (not f, w, g, not c) if f == c else None  # Farmer + Cabbage
        ]
        
        for next_state in moves:
            if next_state and is_valid(next_state) and next_state not in visited:
                visited.add(next_state)
                queue.append((next_state, path + [current]))
                
    return None

if __name__ == "__main__":
    path = solve_wgc_bfs()
    print("Wolf, Goat, Cabbage (BFS) Steps:")
    for step, state in enumerate(path):
        print(f"Step {step}: Farmer={state[0]}, Wolf={state[1]}, Goat={state[2]}, Cabbage={state[3]}")
