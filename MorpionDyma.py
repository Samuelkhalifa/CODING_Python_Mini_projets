board = [[' _ ', ' _ ', ' _ '], [' _ ', ' _ ', ' _ '], [' _ ', ' _ ', ' _ ']]
player = "Joueur 1"

def print_board():
    for i in range(3):
        for j in range(3):
            print(board[i][j], end="")
        print()

def cell_unavailable(row, column):
    if board[row][column] != " _ ":
            print_board()
            print("Cette cellule est déja prise.")
            return True
    
def inputs_of_players():
    while True:
        try:
            input_player = int(input(f" {player} [1-9] > "))
            if 1 <= input_player <= 9:
                return input_player
        except ValueError:
            print("Entrez une valeur correcte")

while True:
    print_board()
    input_player = inputs_of_players()
    row = ""
    column = ""
    match input_player:
        case 1 : 
            row = 0
            column = 0
        case 2 :
            row = 0
            column = 1
        case 3 :
            row = 0
            column = 2
        case 4 :
            row = 1
            column = 0
        case 5 :
            row = 1
            column = 1
        case 6 :
            row = 1
            column = 2
        case 7 :
            row = 2
            column = 0
        case 8 :
            row = 2
            column = 1
        case 9 :
            row = 2
            column = 2

    if player == "Joueur 1":
        if cell_unavailable(row, column):
            continue
        board[row][column] = " X "
        current_player = player
        player = "Joueur 2"
    else:
        if cell_unavailable(row, column):
            continue
        board[row][column] = " O "
        current_player = player
        player = "Joueur 1"
    
    if (board[0][0] == board[0][1] == board[0][2] != " _ ") or (board[1][0] == board[1][1] == board[1][2] != " _ ") or (board[2][0] == board[2][1] == board[2][2] != " _ "):
        print(f"{current_player} a gagné !")
        print_board()
        break
    elif (board[0][0] == board[1][0] == board[2][0] != " _ ") or (board[0][1] == board[1][1] == board[2][1] != " _ ") or (board[0][2] == board[1][2] == board[2][2] != " _ "):      
        print(f"{current_player} a gagné !") 
        print_board()
        break
    elif (board[0][0] == board[1][1] == board[2][2] != " _ ") or (board[0][2] == board[1][1] == board[2][0] != " _ "):
        print(f"{current_player} a gagné !")
        print_board()
        break
    elif " _ " not in board[0] and " _ " not in board[1] and " _ " not in board[2]:
        print("Egalité")
        print_board()
        break



