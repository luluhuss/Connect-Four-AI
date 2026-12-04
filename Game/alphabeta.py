from board import Board

RED = 1
YELLOW = 2
WIN_SCORE = 10**6
NODES = 0


# Precompute all 69 windows once at import time

ROWS, COLS = 6, 7
WINDOWS = []
for r in range(ROWS):
    for c in range(COLS - 3):
        WINDOWS.append([(r, c + i) for i in range(4)])          # Horizontal
for r in range(ROWS - 3):
    for c in range(COLS):
        WINDOWS.append([(r + i, c) for i in range(4)])          # Vertical
for r in range(ROWS - 3):
    for c in range(COLS - 3):
        WINDOWS.append([(r + i, c + i) for i in range(4)])      # Diagonal \
for r in range(3, ROWS):
    for c in range(COLS - 3):
        WINDOWS.append([(r - i, c + i) for i in range(4)])      # Diagonal /

# Return the other player
def opponent(player):
    return RED if player == YELLOW else YELLOW

#Order legal moves centre first: [3, 2, 4, 1, 5, 0, 6]
def order_moves(valid_moves):
    return sorted(valid_moves, key=lambda col: abs(col - 3))

#Place a piece in column and return the row it landed on.
#Bypasses Board.make_move safe only because that method has no side effects beyond setting board.board[row][col].
def fast_make_move(board, col, player):
    for row in range(board.rows - 1, -1, -1):
        if board.board[row][col] == 0:
            board.board[row][col] = player
            return row
    return -1

#Remove the piece at (row, col). O(1)
def fast_undo_move(board, col, row):
    board.board[row][col] = 0

#Return True if placing player at (row, col) created 4 in a row. Only the last placed piece can create a new win, so we check just the four lines passing through that cell.
def check_win_from_move(board, row, col, player):
    grid = board.board
    directions = [(0, 1), (1, 0), (1, 1), (-1, 1)]  # horiz, vert, diag \, diag /

    for dr, dc in directions:
        count = 1
        # Count forward
        r, c = row + dr, col + dc
        while 0 <= r < board.rows and 0 <= c < board.cols and grid[r][c] == player:
            count += 1
            r += dr
            c += dc
        # Count backward
        r, c = row - dr, col - dc
        while 0 <= r < board.rows and 0 <= c < board.cols and grid[r][c] == player:
            count += 1
            r -= dr
            c -= dc
        if count >= 4:
            return True
    return False

#Heuristic score from Yellow's (MAX's) perspective.
# Scores the 69 four cell windows with exponential weights and adds
# a small centre column bonus called only on non terminal positions
def evaluate_board(board):
    score = 0
    grid = board.board

    # Centre column bonus (column 3 participates in the most winning lines)
    for row in range(board.rows):
        if grid[row][3] == YELLOW:
            score += 3
        elif grid[row][3] == RED:
            score -= 3

    # Score all 69 precomputed windows
    for window in WINDOWS:
        y_count = 0
        r_count = 0
        for r, c in window:
            cell = grid[r][c]
            if cell == YELLOW:
                y_count += 1
            elif cell == RED:
                r_count += 1

        # Mixed window: cannot be completed by either player → 0
        if y_count > 0 and r_count > 0:
            continue

        # Non terminal only: a 4-in-a-row would have been caught by the search before calling evaluate_board, so y_count/r_count are ≤ 3.
        if y_count == 3:
            score += 100
        elif y_count == 2:
            score += 10
        elif y_count == 1:
            score += 1
        elif r_count == 3:
            score -= 100
        elif r_count == 2:
            score -= 10
        elif r_count == 1:
            score -= 1

    return score

# returns the score of board from Yellow's perspectiv
def alphabeta(board, depth, player, alpha, beta, last_move=None):
    global NODES
    NODES += 1

    # 1. Did the previous move win? check before anything else
    if last_move is not None:
        last_row, last_col, last_player = last_move
        if check_win_from_move(board, last_row, last_col, last_player):
            return (WIN_SCORE + depth) if last_player == YELLOW \
                   else (-WIN_SCORE - depth)

    valid_moves = order_moves(board.get_valid_moves())

    # 2. Full board --> draw
    if not valid_moves:
        return 0

    # 3. Horizon --> heuristic
    if depth <= 0:
        return evaluate_board(board)

    # 4. MAX node (Yellow)
    if player == YELLOW:
        best_score = -float("inf")
        for col in valid_moves:
            row = fast_make_move(board, col, player)
            score = alphabeta(board, depth - 1, opponent(player), alpha, beta, (row, col, player))
            fast_undo_move(board, col, row)

            if score > best_score:
                best_score = score
            if best_score > alpha:
                alpha = best_score
            if alpha >= beta:
                break
        return best_score

    # 5. MIN node (Red)
    else:
        best_score = float("inf")
        for col in valid_moves:
            row = fast_make_move(board, col, player)
            score = alphabeta(board, depth - 1, opponent(player), alpha, beta, (row, col, player))
            fast_undo_move(board, col, row)

            if score < best_score:
                best_score = score
            if best_score < beta:
                beta = best_score
            if alpha >= beta:
                break
        return best_score

#Return (best_column, best_score) for player using Alpha-Beta.
#Returns (None, 0) if the board is full or already terminal
def choose_best_move(board, depth, player):
    """Return (best_column, best_score) for `player` using Alpha-Beta.
    Returns (None, 0) if the board is full or already terminal."""
    global NODES
    NODES = 0

    # Terminal guard 
    if board.check_winner(YELLOW) or board.check_winner(RED):
        return None, 0

    valid_moves = order_moves(board.get_valid_moves())
    if not valid_moves:
        return None, 0

    best_col = valid_moves[0]
    alpha = -float("inf")
    beta = float("inf")

    if player == YELLOW:
        best_score = -float("inf")
        for col in valid_moves:
            row = fast_make_move(board, col, player)
            # Instant-win shortcut: a win at the root is the fastest possible
            # win, so no other move can beat it — return immediately.
            if check_win_from_move(board, row, col, player):
                fast_undo_move(board, col, row)
                return col, WIN_SCORE + depth
            score = alphabeta(board, depth - 1, opponent(player), alpha, beta, (row, col, player))
            fast_undo_move(board, col, row)

            if score > best_score:
                best_score = score
                best_col = col
            if best_score > alpha:
                alpha = best_score
    else:
        best_score = float("inf")
        for col in valid_moves:
            row = fast_make_move(board, col, player)
            if check_win_from_move(board, row, col, player):
                fast_undo_move(board, col, row)
                return col, -WIN_SCORE - depth
            score = alphabeta(board, depth - 1, opponent(player), alpha, beta, (row, col, player))
            fast_undo_move(board, col, row)

            if score < best_score:
                best_score = score
                best_col = col
            if best_score < beta:
                beta = best_score

    return best_col, best_score


