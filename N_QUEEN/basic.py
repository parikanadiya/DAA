def safe(board, row, col, n):
    for i in range(row):
        if board[i] == col:
            return False
        if abs(board[i] - col) == abs(i - row):
            return False
    return True


def solve(board, row, n):
    if row == n:
        return True

    for col in range(n):
        if safe(board, row, col, n):
            board[row] = col

            if solve(board, row + 1, n):
                return True

            board[row] = -1

    return False


n = 4
board = [-1] * n

if solve(board, 0, n):
    for i in range(n):
        print("." * board[i] + "Q" + "." * (n-board[i]-1))
else:
    print("No solution")