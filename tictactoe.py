import copy

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """Returns the starting empty board."""
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """Returns which player's turn it is (X or O)."""
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)
    # X goes first, so if counts are equal it's X's turn
    if x_count <= o_count:
        return X
    else:
        return O


def actions(board):
    """Returns set of all possible actions (i, j) on the board."""
    possible_actions = set()
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                possible_actions.add((i, j))
    return possible_actions


def result(board, action):
    """Returns the board that results from making a move."""
    i, j = action
    if board[i][j] != EMPTY:
        raise Exception("Invalid action: cell already taken")
    new_board = copy.deepcopy(board)
    new_board[i][j] = player(board)
    return new_board


def winner(board):
    """Returns the winner of the game (X, O, or None)."""
    # Check rows
    for row in board:
        if row[0] == row[1] == row[2] and row[0] is not None:
            return row[0]

    # Check columns
    for j in range(3):
        if board[0][j] == board[1][j] == board[2][j] and board[0][j] is not None:
            return board[0][j]

    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not None:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not None:
        return board[0][2]

    return None


def terminal(board):
    """Returns True if game is over, False otherwise."""
    # Game over if there's a winner
    if winner(board) is not None:
        return True
    # Game over if no empty cells (tie)
    for row in board:
        if EMPTY in row:
            return False
    return True


def utility(board):
    """Returns 1 if X won, -1 if O won, 0 if tie."""
    w = winner(board)
    if w == X:
        return 1
    elif w == O:
        return -1
    else:
        return 0


def minimax(board):
    """Returns the optimal action for the current player."""
    if terminal(board):
        return None

    current = player(board)

    if current == X:
        # X wants to maximize
        best_value = float('-inf')
        best_action = None
        for action in actions(board):
            value = min_value(result(board, action))
            if value > best_value:
                best_value = value
                best_action = action
        return best_action
    else:
        # O wants to minimize
        best_value = float('inf')
        best_action = None
        for action in actions(board):
            value = max_value(result(board, action))
            if value < best_value:
                best_value = value
                best_action = action
        return best_action


def max_value(board):
    """Returns the maximum utility value for X."""
    if terminal(board):
        return utility(board)
    v = float('-inf')
    for action in actions(board):
        v = max(v, min_value(result(board, action)))
    return v


def min_value(board):
    """Returns the minimum utility value for O."""
    if terminal(board):
        return utility(board)
    v = float('inf')
    for action in actions(board):
        v = min(v, max_value(result(board, action)))
    return v