import random

N = 4


def create_board():
    """Create a board with one randomly placed queen in each column."""
    board = [[0 for _ in range(N)] for _ in range(N)]

    for col in range(N):
        row = random.randint(0, N - 1)
        board[row][col] = 1

    return board


def cost(board):
    """Count pairs of queens attacking each other diagonally."""
    conflicts = 0

    for col in range(N):
        for row in range(N):
            if board[row][col] == 1:
                for next_col in range(col + 1, N):
                    for next_row in range(N):
                        if board[next_row][next_col] == 1:
                            if abs(row - next_row) == abs(col - next_col):
                                conflicts += 1

    return conflicts


def display(board):
    for row in board:
        print(row)


def hill_climbing():
    while True:
        board = create_board()
        print("Initial board:")
        display(board)

        while True:
            current_cost = cost(board)

            if current_cost == 0:
                print("Solution found:")
                display(board)
                return

            best_board = None
            best_cost = current_cost

            # Try moving the queen in each column to every other row.
            for col in range(N):
                for row in range(N):
                    if board[row][col] == 0:
                        new_board = [r[:] for r in board]

                        # Remove the queen from the current column.
                        for i in range(N):
                            new_board[i][col] = 0

                        # Place it in the new row.
                        new_board[row][col] = 1
                        new_cost = cost(new_board)

                        if new_cost < best_cost:
                            best_cost = new_cost
                            best_board = new_board

            # If no better neighbour exists, restart with a new board.
            if best_board is None:
                break

            board = best_board


if __name__ == "__main__":
    hill_climbing()
