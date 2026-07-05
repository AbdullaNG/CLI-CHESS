letter_values = {"a": 0, "b": 1, "c": 2, "d": 3, "e": 4, "f": 5, "g": 6, "h": 7}
promotion_figures = {
    "white": {"rook": "♜ ", "knight": "♞ ", "bishop": "♝ ", "queen": "♛ "},
    "black": {"rook": "♖ ", "knight": "♘ ", "bishop": "♗ ", "queen": "♕ "},
}
rook0_moved = {"white": False, "black": False}
rook7_moved = {"white": False, "black": False}
king_moved = {"white": False, "black": False}
white_figures = "♜♞♝♚♛♟"
black_figures = "♖♘♗♔♕♙"
turn = "white"
opponent_figures = black_figures
moves_happened = 0

board = [["  " for i in range(8)] for i in range(8)]
for p in range(len(board[1])):
    board[1][p] = "♟ "
    board[6][p] = "♙ "
board[0][0], board[0][7], board[7][0], board[7][7] = "♜ ", "♜ ", "♖ ", "♖ "
board[0][1], board[0][6], board[7][1], board[7][6] = "♞ ", "♞ ", "♘ ", "♘ "
board[0][2], board[0][5], board[7][2], board[7][5] = "♝ ", "♝ ", "♗ ", "♗ "
board[0][3], board[0][4], board[7][3], board[7][4] = "♛ ", "♚ ", "♕ ", "♔ "


def print_board():
    print("      ______________________________")
    print("     |                              |")
    print("     |          CHESS V1.0          |")
    print("     |______________________________|")
    print("  " + "+----" * 8 + "+")
    if turn == "white":
        for i in range(7, -1, -1):
            print(f"{i + 1} | " + " | ".join(board[i]) + " |")
            print("  " + "+----" * 8 + "+")
            if i == 0:
                print("", "a", "b", "c", "d", "e", "f", "g", "h", "\n", sep="    ")
    else:
        for i in range(8):
            print(f"{i + 1} | " + " | ".join(board[i][::-1]) + " |")
            print("  " + "+----" * 8 + "+")
            if i == 7:
                print("", "h", "g", "f", "e", "d", "c", "b", "a", "\n", sep="    ")


def pawn_promotion(color):
    while True:
        figure = input("Choose a figure for promotion(rook, knight, bishop, queen): ").lower()
        if figure in ["rook", "knight", "bishop", "queen"]:
            return promotion_figures[color][figure]
        else:
            print("Enter a valid name!")


def valid_white_pawn_moves(row1, col1):
    valid_moves = []
    if board[row1 + 1][col1] == "  ":
        valid_moves.append((row1 + 1, col1))
        if row1 == 1 and board[row1 + 2][col1] == "  ":
            valid_moves.append((row1 + 2, col1))
    if col1 > 0 and col1 < 7:
        if board[row1 + 1][col1 + 1][0] in black_figures:
            valid_moves.append((row1 + 1, col1 + 1))
        if board[row1 + 1][col1 - 1][0] in black_figures:
            valid_moves.append((row1 + 1, col1 - 1))
    elif col1 == 0:
        if board[row1 + 1][col1 + 1][0] in black_figures:
            valid_moves.append((row1 + 1, col1 + 1))
    elif col1 == 7:
        if board[row1 + 1][col1 - 1][0] in black_figures:
            valid_moves.append((row1 + 1, col1 - 1))
    return valid_moves


def valid_black_pawn_moves(row1, col1):
    valid_moves = []
    if board[row1 - 1][col1] == "  ":
        valid_moves.append((row1 - 1, col1))
        if row1 == 6 and board[row1 - 2][col1] == "  ":
            valid_moves.append((row1 - 2, col1))
    if col1 > 0 and col1 < 7:
        if board[row1 - 1][col1 + 1][0] in white_figures:
            valid_moves.append((row1 - 1, col1 + 1))
        if board[row1 - 1][col1 - 1][0] in white_figures:
            valid_moves.append((row1 - 1, col1 - 1))
    elif col1 == 0:
        if board[row1 - 1][col1 + 1][0] in white_figures:
            valid_moves.append((row1 - 1, col1 + 1))
    elif col1 == 7:
        if board[row1 - 1][col1 - 1][0] in white_figures:
            valid_moves.append((row1 - 1, col1 - 1))
    return valid_moves


def valid_rook_moves(row1, col1):
    valid_moves = []
    count = 1
    while True:
        if row1 - count < 0:
            break
        elif board[row1 - count][col1] != "  " and board[row1 - count][col1][0] not in opponent_figures:
            break
        elif board[row1 - count][col1][0] in opponent_figures:
            valid_moves.append((row1 - count, col1))
            break
        else:
            valid_moves.append((row1 - count, col1))
            count += 1
    count = 1
    while True:
        if row1 + count > 7:
            break
        elif board[row1 + count][col1] != "  " and board[row1 + count][col1][0] not in opponent_figures:
            break
        elif board[row1 + count][col1][0] in opponent_figures:
            valid_moves.append((row1 + count, col1))
            break
        else:
            valid_moves.append((row1 + count, col1))
            count += 1
    count = 1
    while True:
        if col1 - count < 0:
            break
        elif board[row1][col1 - count] != "  " and board[row1][col1 - count][0] not in opponent_figures:
            break
        elif board[row1][col1 - count][0] in opponent_figures:
            valid_moves.append((row1, col1 - count))
            break
        else:
            valid_moves.append((row1, col1 - count))
            count += 1
    count = 1
    while True:
        if col1 + count > 7:
            break
        elif board[row1][col1 + count] != "  " and board[row1][col1 + count][0] not in opponent_figures:
            break
        elif board[row1][col1 + count][0] in opponent_figures:
            valid_moves.append((row1, col1 + count))
            break
        else:
            valid_moves.append((row1, col1 + count))
            count += 1
    return valid_moves


def valid_bishop_moves(row1, col1):
    valid_moves = []
    count = 1
    while True:
        if row1 - count < 0 or col1 - count < 0:
            break
        elif board[row1 - count][col1 - count] != "  " and board[row1 - count][col1 - count][0] not in opponent_figures:
            break
        elif board[row1 - count][col1 - count][0] in opponent_figures:
            valid_moves.append((row1 - count, col1 - count))
            break
        else:
            valid_moves.append((row1 - count, col1 - count))
            count += 1
    count = 1
    while True:
        if row1 + count > 7 or col1 + count > 7:
            break
        elif board[row1 + count][col1 + count] != "  " and board[row1 + count][col1 + count][0] not in opponent_figures:
            break
        elif board[row1 + count][col1 + count][0] in opponent_figures:
            valid_moves.append((row1 + count, col1 + count))
            break
        else:
            valid_moves.append((row1 + count, col1 + count))
            count += 1
    count = 1
    while True:
        if row1 - count < 0 or col1 + count > 7:
            break
        elif board[row1 - count][col1 + count] != "  " and board[row1 - count][col1 + count][0] not in opponent_figures:
            break
        elif board[row1 - count][col1 + count][0] in opponent_figures:
            valid_moves.append((row1 - count, col1 + count))
            break
        else:
            valid_moves.append((row1 - count, col1 + count))
            count += 1
    count = 1
    while True:
        if row1 + count > 7 or col1 - count < 0:
            break
        elif board[row1 + count][col1 - count] != "  " and board[row1 + count][col1 - count][0] not in opponent_figures:
            break
        elif board[row1 + count][col1 - count][0] in opponent_figures:
            valid_moves.append((row1 + count, col1 - count))
            break
        else:
            valid_moves.append((row1 + count, col1 - count))
            count += 1
    return valid_moves


def valid_knight_moves(row1, col1):
    all_moves = []
    valid_moves = []
    invalid_moves = []
    if row1 + 2 < 8 and col1 + 1 < 8:
        all_moves.append((row1 + 2, col1 + 1))
    if row1 + 1 < 8 and col1 + 2 < 8:
        all_moves.append((row1 + 1, col1 + 2))
    if row1 + 2 < 8 and col1 - 1 > -1:
        all_moves.append((row1 + 2, col1 - 1))
    if row1 + 1 < 8 and col1 - 2 > -1:
        all_moves.append((row1 + 1, col1 - 2))
    if row1 - 2 > -1 and col1 + 1 < 8:
        all_moves.append((row1 - 2, col1 + 1))
    if row1 - 1 > -1 and col1 + 2 < 8:
        all_moves.append((row1 - 1, col1 + 2))
    if row1 - 2 > -1 and col1 - 1 > -1:
        all_moves.append((row1 - 2, col1 - 1))
    if row1 - 1 > -1 and col1 - 2 > -1:
        all_moves.append((row1 - 1, col1 - 2))

    for i in range(len(all_moves)):
        current_square = board[all_moves[i][0]][all_moves[i][1]][0]
        if current_square != " " and current_square not in opponent_figures:
            invalid_moves.append(all_moves[i])
    for i in all_moves:
        if i not in invalid_moves:
            valid_moves.append(i)
    return valid_moves


def valid_king_moves(row1, col1):
    all_moves = []
    valid_moves = []
    invalid_moves = []
    if row1 + 1 < 8:
        all_moves.append((row1 + 1, col1))
    if row1 - 1 > -1:
        all_moves.append((row1 - 1, col1))
    if col1 + 1 < 8:
        all_moves.append((row1, col1 + 1))
    if col1 - 1 > -1:
        all_moves.append((row1, col1 - 1))
    if row1 + 1 < 8 and col1 + 1 < 8:
        all_moves.append((row1 + 1, col1 + 1))
    if row1 + 1 < 8 and col1 - 1 > -1:
        all_moves.append((row1 + 1, col1 - 1))
    if row1 - 1 > -1 and col1 + 1 < 8:
        all_moves.append((row1 - 1, col1 + 1))
    if row1 - 1 > -1 and col1 - 1 > -1:
        all_moves.append((row1 - 1, col1 - 1))

    for i in range(len(all_moves)):
        current_square = board[all_moves[i][0]][all_moves[i][1]][0]
        if current_square != " " and current_square not in opponent_figures:
            invalid_moves.append(all_moves[i])
    for i in all_moves:
        if i not in invalid_moves:
            valid_moves.append(i)
    return valid_moves


def figure_valid_moves(row1, col1):
    figure = board[row1][col1][0]
    match figure:
        case "♟":
            figure = valid_white_pawn_moves(row1, col1)
            if type(figure) == str:
                return figure
            valid_moves = figure
        case "♙":
            figure = valid_black_pawn_moves(row1, col1)
            if type(figure) == str:
                return figure
            valid_moves = figure
        case "♜" | "♖":
            valid_moves = valid_rook_moves(row1, col1)
        case "♝" | "♗":
            valid_moves = valid_bishop_moves(row1, col1)
        case "♛" | "♕":
            valid_moves = valid_rook_moves(row1, col1) + valid_bishop_moves(row1, col1)
        case "♞" | "♘":
            valid_moves = valid_knight_moves(row1, col1)
        case "♚" | "♔":
            valid_moves = valid_king_moves(row1, col1)
    return valid_moves


def valid_move(row1, col1, row2, col2):
    figure = board[row1][col1][0]
    target = (row2, col2)

    if turn == "white":
        if figure in black_figures:
            return False
    else:
        if figure in white_figures:
            return False

    if figure == " ":
        return False

    valid_moves = figure_valid_moves(row1, col1)

    if target in valid_moves:
        return True
    return False


def can_castle(row1, col1, row2, col2):
    global opponent_figures, king_moved, rook0_moved, rook7_moved
    opponent_valid_moves = []
    right_king_moves = [(row1, col1 + 1), (row1, col1 + 2)]
    left_king_moves = [(row1, col1 - 1), (row1, col1 - 2), (row1, col1 - 3)]

    if board[row1][col1][0] not in "♚♔":
        return False
    if king_moved[turn] is True:
        return False
    real_opponent_figures = opponent_figures
    opponent_figures = black_figures if turn == "black" else white_figures
    for row in range(8):
        for col in range(8):
            if board[row][col][0] in real_opponent_figures:
                opponent_valid_moves += figure_valid_moves(row, col)
    opponent_figures = real_opponent_figures

    if (row1, col1) in opponent_valid_moves:
        return False
    if valid_move(row1, col1, row2, col2) or (row2, col2) not in [(row1, col1 + 2), (row1, col1 - 2)]:
        return False
    if col2 > col1:
        if turn ==  "white":
            if rook7_moved["white"]:
                return False
            if board[0][7][0] != "♜":
                return False
        else:
            if rook7_moved["black"]:
                return False
            if board[7][7][0] != "♖":
                return False
        for i in right_king_moves:
            if board[i[0]][i[1]] != "  " or i in opponent_valid_moves:
                return False
        if board[row1][col1][0] == "♚":
            king_moved["white"] = True
            rook7_moved["white"] = True
        else:
            king_moved["black"] = True
            rook7_moved["black"] = True
    elif col2 < col1:
        if turn ==  "white":
            if rook0_moved["white"]:
                return False
            if board[0][0][0] != "♜":
                return False
        else:
            if rook0_moved["black"]:
                return False
            if board[7][0][0] != "♖":
                return False
        for i in left_king_moves:
            if board[i[0]][i[1]] != "  " or (i in opponent_valid_moves and i != (row1, col1 - 3)):
                return False
        if board[row1][col1][0] == "♚":
            king_moved["white"] = True
            rook0_moved["white"] = True
        else:
            king_moved["black"] = True
            rook0_moved["black"] = True
    return True


def king_on_check(row1, col1, row2, col2):
    global opponent_figures, board
    opponent_valid_moves = []
    current_board = [i[:] for i in board]
    figure = board[row1][col1]
    board[row1][col1] = "  "
    board[row2][col2] = figure
    real_opponent_figures = opponent_figures
    opponent_figures = black_figures if turn == "black" else white_figures
    for row in range(8):
        for col in range(8):
            if board[row][col][0] in real_opponent_figures:
                opponent_valid_moves += figure_valid_moves(row, col)
    opponent_figures = real_opponent_figures

    for row in range(8):
        for col in range(8):
            if board[row][col][0] == "♚":
                if turn == "white":
                    king_coord = (row, col)
            elif board[row][col][0] == "♔":
                if turn == "black":
                    king_coord = (row, col)

    board = current_board
    for coord in opponent_valid_moves:
        if coord == king_coord:
            return True
    return False


def insufficient_material():
    figures = []
    bishop_coords = []
    for row in range(8):
        for col in range(8):
            if board[row][col] != "  ":
                figures.append(board[row][col][0])
                if board[row][col][0] in "♝♗":
                    bishop_coords.append((row, col))
    if len(figures) == 2 and "♚" in figures and "♔" in figures:
        return True
    if len(figures) == 3:
        if "♚" in figures and "♝" in figures and "♔" in figures:
            return True
        if "♔" in figures and "♗" in figures and "♚" in figures:
            return True
        if "♚" in figures and "♞" in figures and "♔" in figures:
            return True
        if "♔" in figures and "♘" in figures and "♚" in figures:
            return True
    if len(figures) == 4:
        if "♔" in figures and "♗" in figures and "♚" in figures and "♝" in figures:
            if sum(bishop_coords[0]) % 2 == sum(bishop_coords[1]) % 2:
                return True
    return False


def game_over():
    global board, opponent_figures
    friendly_figures = black_figures if turn == "black" else white_figures
    valid_moves = []
    opponent_valid_moves = []
    current_board = [i[:] for i in board]

    for row in range(8):
        for col in range(8):
            if board[row][col][0] == "♚":
                if turn == "white":
                    king_coord = (row, col)
            elif board[row][col][0] == "♔":
                if turn == "black":
                    king_coord = (row, col)

    real_opponent_figures = opponent_figures
    opponent_figures = black_figures if turn == "black" else white_figures
    for row in range(8):
        for col in range(8):
            if board[row][col][0] in real_opponent_figures:
                opponent_valid_moves += figure_valid_moves(row, col)
    opponent_figures = real_opponent_figures
    board = current_board

    for row in range(8):
        for col in range(8):
            if board[row][col][0] in friendly_figures:
                valid_moves.append(((row, col), figure_valid_moves(row, col)))

    for figure in valid_moves:
        for move in figure[1]:
            if not king_on_check(figure[0][0], figure[0][1], move[0], move[1]):
                return False

    for coord in opponent_valid_moves:
        if coord == king_coord:
            print("\n" * 50)
            print("                                              _______________")
            print("                                             |               |")
            print(f"                                            |  {'Black' if turn == 'white' else 'White'} won!  |")
            print("                                             |_______________|")
            print_board()
            return True
    print('\n' * 50)
    print("                                              _______________")
    print("                                             |               |")
    print("                                             |   Stalemate!  |")
    print("                                             |_______________|")
    print_board()
    return True


def make_move(row1, col1, row2, col2):
    global turn, rook0_moved, rook7_moved, king_moved, moves_happened, opponent_figures
    if can_castle(row1, col1, row2, col2):
        king = board[row1][col1]
        board[row1][col1] = "  "
        board[row1][col2] = king
        if col2 > col1:
            rook = board[row1][7]
            board[row1][7] = "  "
            board[row1][5] = rook
        else:
            rook = board[row1][0]
            board[row1][0] = "  "
            board[row1][3] = rook
        turn = "black" if turn == "white" else "white"
        moves_happened += 1
    else:
        if valid_move(row1, col1, row2, col2):
            current_figure = board[row1][col1]
            
            if king_on_check(row1, col1, row2, col2):
                print('\n' * 50)
                print("                                              _______________")
                print("                                             |               |")
                print("                                             |     Check!    |")
                print("                                             |_______________|")
                return None

            if current_figure[0] in "♟♙" or board[row2][col2] != "  ":
                moves_happened = 0
            else:
                moves_happened += 1

            board[row1][col1] = "  "
            if current_figure[0] == "♟" and row2 == 7:
                board[row2][col2] = pawn_promotion("white")
            elif current_figure[0] == "♙" and row2 == 0:
                board[row2][col2] = pawn_promotion("black")
            else:
                board[row2][col2] = current_figure

            turn = "black" if turn == "white" else "white"
            opponent_figures = black_figures if turn == "white" else white_figures

            if current_figure[0] in "♜♖":
                if row1 == 0 and col1 == 0:
                    rook0_moved["white"] = True
                elif row1 == 0 and col1 == 7:
                    rook7_moved["white"] = True
                elif row1 == 7 and col1 == 0:
                    rook0_moved["black"] = True
                elif row1 == 7 and col1 == 7:
                    rook7_moved["black"] = True
            elif current_figure[0] in "♚♔":
                if row1 == 0 and col1 == 4:
                    king_moved["white"] = True
                elif row1 == 7 and col1 == 4:
                    king_moved["black"] = True
        else:
            print('\n' * 50)
            print("                                              _______________")
            print("                                             |               |")
            print("                                             | Invalid move! |")
            print("                                             |_______________|")


print("\n" * 10)
while True:
    if game_over():
        break
    if moves_happened == 150:
        print("Draw by 75-move rule")
        break
    print_board()
    if insufficient_material():
            print("Draw by 'Insufficent mating material' rule")
            break
    print(f"Turn of {turn}")
    move_or_exit = input("Enter 'exit' or your move(e.g. a2 a3): ").lower()
    if move_or_exit == 'exit':
        break
    move = [list(i) for i in move_or_exit.split()]
    try:
        moves = (
            int(move[0][1]) - 1,
            letter_values[move[0][0]],
            int(move[1][1]) - 1,
            letter_values[move[1][0]],
        )
        opponent_figures = black_figures if turn == "white" else white_figures
        print('\n' * 50)
        make_move(*moves)
    except (KeyError, NameError, IndexError, ValueError):
        print('\n' * 50)
        print("                                              _______________")
        print("                                             |               |")
        print("                                             | Invalid move! |")
        print("                                             |_______________|")
