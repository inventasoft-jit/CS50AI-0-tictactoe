"""
Tic Tac Toe Player
"""

import math

X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    # Count X's and O's
    x_count = sum(row.count(X) for row in board)
    o_count = sum(row.count(O) for row in board)
    if x_count > o_count:
        return O
    else:
        return X


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    freeCells = set()
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                freeCells.add((i, j))
    return freeCells


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    if action[0] not in [0, 1, 2] or action[1] not in [0, 1, 2]:
        raise Exception("Invalid action")
    
    if board[action[0]][action[1]] is not EMPTY:
        raise Exception("Invalid action")

    # Create a deep copy of the board
    newBoard = [row[:] for row in board]
        
    newBoard[action[0]][action[1]] = player(board)

    return newBoard


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    # Check rows and columns
    for i in range(3):
        if board[i][0] == board[i][1] == board[i][2] and board[i][0] is not EMPTY:
            return board[i][0]
        if board[0][i] == board[1][i] == board[2][i] and board[0][i] is not EMPTY:
            return board[0][i]
    
    # Check diagonals
    if board[0][0] == board[1][1] == board[2][2] and board[0][0] is not EMPTY:
        return board[0][0]
    if board[0][2] == board[1][1] == board[2][0] and board[0][2] is not EMPTY:
        return board[0][2]
    return None
    

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board) is not None:
        return True
    for row in board:
        if EMPTY in row:
            return False
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    win = winner(board)
    if win == X:
        return 1
    elif win == O:
        return -1
    else:
        return 0


def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None
    
    # Minimax algorithm with alpha-beta pruning
    playerTurn = player(board)  # Get current player

    if playerTurn == X:
        # Check for immediate winning move
        for action in actions(board):
            if (1 == utility(result(board, action))):
                return action
            
        # If no immediate winning move, check for blocking opponent's winning move
        for action in actions(board):
            candidate = result(board, action)
            for nextAction in actions(candidate):
                if (-1 == utility(result(candidate, nextAction))):
                    return nextAction

        # Find a winning move
        for action in actions(board):
            value = max_value(result(board, action), -math.inf, math.inf)
            if (value == 1):
                return action

        # If no winning move found, find one that leads to a draw or the least bad outcome
        for action in actions(board):
            value = min_value(result(board, action), -math.inf, math.inf)
            if (value == 0):
                return action
            
        return action

    else:
        # Check for immediate winning move
        for action in actions(board):
            if (-1 == utility(result(board, action))):
                return action

        # If no immediate winning move, check for blocking opponent's winning move
        for action in actions(board):
            candidate = result(board, action)
            for nextAction in actions(candidate):
                if (1 == utility(result(candidate, nextAction))):
                    return nextAction

        # Find a winning move
        for action in actions(board):
            value = min_value(result(board, action), -math.inf, math.inf)
            if (value == -1):
                return action

        # If no winning move found, find one that leads to a draw or the least bad outcome
        for action in actions(board):
            value = max_value(result(board, action), -math.inf, math.inf)
            if (value == 0):
                return action
        
        return action  # Return last action if no optimal found


def max_value(board, alpha, beta):
    if terminal(board):
        return utility(board)
    v = -math.inf
    for action in actions(board):
        v = max(v, min_value(result(board, action), alpha, beta))
        alpha = max(alpha, v)
        if beta >= alpha:
            break  # Beta cut-off
    return v


def min_value(board, alpha, beta):
    if terminal(board):
        return utility(board)
    v = math.inf
    for action in actions(board):
        v = min(v, max_value(result(board, action), alpha, beta))
        beta = min(beta, v)
        if beta <= alpha:
            break  # Alpha cut-off
    return v

