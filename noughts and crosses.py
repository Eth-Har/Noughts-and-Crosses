board = [["1","2","3"],
         ["4","5","6"],
         ["7","8","9"]]

def displayboard():
    print(" ", board[0][0], "│", board[0][1], "│", board[0][2])
    print(" ───┼───┼───")
    print(" ", board[1][0], "│", board[1][1], "│", board[1][2])
    print(" ───┼───┼───")
    print(" ", board[2][0], "│", board[2][1], "│", board[2][2])

def check_win(board, player):
    won = False
    if board[0][0] == player and board[0][1] == player and board[0][2] == player:
        won = True
    elif board[1][0] == player and board[1][1] == player and board[1][2] == player:
        won = True
    elif board[2][0] == player and board[2][1] == player and board[2][2] == player:
        won = True
    elif board[0][0] == player and board[1][0] == player and board[2][0] == player:
        won = True
    elif board[0][1] == player and board[1][1] == player and board[2][1] == player:
        won = True
    elif board[0][2] == player and board[1][2] == player and board[2][2] == player:
        won = True
    elif board[0][0] == player and board[1][1] == player and board[2][2] == player:
        won = True
    elif board[0][2] == player and board[1][1] == player and board[2][0] == player:
        won = True
    return won

def play_game():
    count = 0
    displayboard()

    for i in range(9):
        if count % 2 == 0:
            current_player = "X"
        else:
            current_player = "O"
        count += 1

        play_1 = input("Where would you like to place your " + current_player + "? ")

        # Place marker
        if play_1 == "1":
            board[0][0] = current_player
        elif play_1 == "2":
            board[0][1] = current_player
        elif play_1 == "3":
            board[0][2] = current_player
        elif play_1 == "4": 
            board[1][0] = current_player
        elif play_1 == "5":
            board[1][1] = current_player
        elif play_1 == "6":
            board[1][2] = current_player
        elif play_1 == "7":
            board[2][0] = current_player
        elif play_1 == "8":
            board[2][1] = current_player
        elif play_1 == "9":
            board[2][2] = current_player
        else:
            print("Invalid input. Try again.")
            count -= 1
            continue
        
        displayboard()

        # Check for win after every move
        if check_win(board, current_player):
            print("Player", current_player, "wins!")
            return
    
    print("It's a draw!")

play_game()

