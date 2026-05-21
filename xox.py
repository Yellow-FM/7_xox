import random

def print_board(board):
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---+---+---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---+---+---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")

def check_winner(board, player):
    win = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]
    for a,b,c in win:
        if board[a] == board[b] == board[c] == player:
            return True
    return False

board = ["1","2","3","4","5","6","7","8","9"]
player = "X"
bot = "O"
free_cells = [1,2,3,4,5,6,7,8,9]

for turn in range(9):
    print_board(board)

    if player == "X":
        move = int(input("Твой ход. Введи номер клетки: "))
    else:
        move = random.choice(free_cells)
        print(f"Бот выбрал клетку {move}")

    board[move-1] = player
    free_cells.remove(move)

    if check_winner(board, player):
        print_board(board)
        if player == "X":
            print("Ты победил!")
        else:
            print("Бот победил!")
        break

    player = bot if player == "X" else "X"
else:
    print_board(board)
    print("Ничья!")