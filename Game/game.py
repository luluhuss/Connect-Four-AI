from board import Board
def get_human_move(board):
    valid_moves=board.get_valid_moves()
    print("Available columns:", valid_moves)

    while True:
        try:
            col=int(input("Choose a column: "))

            if col in valid_moves:
                return col #human move
            else:
                print("Invalid column! Choose an available column.")

        except ValueError:
            print("Invalid input! You have to enter an integer column number from the available columns.")

def play_game():
    board=Board()

    current_player=1
    while True:
        if current_player==1:
            human_move=get_human_move(board)                 
            board.make_move(human_move,current_player)        #human move
            board.display_board()                             #display board after the move
            if board.check_winner(current_player)==True:      #check winner
                print("HUMAN WINS :) !")
                break

            if board.is_draw():                               #check draw
                print("GAME OVER ! Its a Draw.")
                break

            current_player=2                                  #change player 

  
#didnt implementthe AI making move yet==========================


if __name__ == "__main__": #-----------------to start game directly
    play_game()
#------------------------------------------------------------------


b = Board()
move = get_human_move(b)
print("Returned move:", move)
b.display_board()