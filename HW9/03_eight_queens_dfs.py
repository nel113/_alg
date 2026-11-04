def solve_n_queens(n=8):
    solutions = []
    # board[i] will store the column position of the queen in row i
    board = [-1] * n

    def is_safe(row, col):
        # Check if placing a queen at (row, col) conflicts with previous queens
        for i in range(row):
            if board[i] == col or abs(board[i] - col) == abs(i - row):
                return False
        return True

    def dfs(row):
        if row == n:
            solutions.append(board.copy())
            return
        for col in range(n):
            if is_safe(row, col):
                board[row] = col
                dfs(row + 1)
                board[row] = -1 # Backtrack

    dfs(0)
    return solutions

if __name__ == "__main__":
    sols = solve_n_queens(8)
    print(f"Total solutions for 8 Queens: {len(sols)}")
    print("First solution (column index for each row):", sols[0])
