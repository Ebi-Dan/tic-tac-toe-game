def play(board):
    WIN_LINES = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    # --- Input Validation ---
    if len(board) != 9:
        raise ValueError("Board must contain exactly 9 elements.")
    if not all(v in ('x', 'o', '') for v in board):
        raise ValueError("Board can only contain 'x', 'o', or ''.")
    
    x_count = board.count('x')
    o_count = board.count('o')
    if abs(x_count - o_count) > 1:
        raise ValueError("Invalid board state: x_count and o_count differ by more than 1.")
    
    # Determine current player
    player = 'x' if x_count == o_count else 'o'
    opponent = 'o' if player == 'x' else 'x'

    # Cache empty squares
    empty_squares = [i for i, v in enumerate(board) if v == '']

    # --- Helper function: find forks ---
    def find_forks(p):
        forks = []
        for i in empty_squares:
            temp = board[:]
            temp[i] = p
            win_moves = 0
            for a, b, c in WIN_LINES:
                line = [temp[a], temp[b], temp[c]]
                if line.count(p) == 2 and line.count('') == 1:
                    win_moves += 1
            if win_moves >= 2:
                forks.append(i)
        return forks

    # --- Strategy Rules ---
    # 1 Win if possible
    for a, b, c in WIN_LINES:
        line = [board[a], board[b], board[c]]
        if line.count(player) == 2 and line.count('') == 1:
            return [a, b, c][line.index('')]

    # 2️ Block opponent's win
    for a, b, c in WIN_LINES:
        line = [board[a], board[b], board[c]]
        if line.count(opponent) == 2 and line.count('') == 1:
            return [a, b, c][line.index('')]

    # 3️ Take center if available
    if board[4] == '':
        return 4

    # 4️ Create fork
    my_forks = find_forks(player)
    if my_forks:
        return my_forks[0]

    # 5️ Block opponent fork
    opp_forks = find_forks(opponent)
    if opp_forks:
        return opp_forks[0]

    # 6️ Opposite corner strategy
    opposite_corners = {0: 8, 2: 6, 6: 2, 8: 0}
    for corner, opposite in opposite_corners.items():
        if board[corner] == opponent and board[opposite] == '':
            return opposite

    # 7️ Take any available corner
    for i in [0, 2, 6, 8]:
        if board[i] == '':
            return i

    # 8️ Take any available side
    for i in [1, 3, 5, 7]:
        if board[i] == '':
            return i

    # 9️ If board is full (no valid move), raise error
    raise RuntimeError("No valid move available — board appears to be full or invalid.")
