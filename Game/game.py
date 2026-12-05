from board import Board
from alphabeta import choose_best_move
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
    depth=int(input("Please enter the depth (2 , 6 , 10): "))      

    current_player=1  #initialy human starts
    while True:
        if current_player==1:  #humans turn
            human_move=get_human_move(board)                 
            board.make_move(human_move,current_player)        #human move
            board.display_board()                             #display board after the move
            print("                                     ")                           #display board after the move
            print("                                     ")                           #display board after the move



            if board.check_winner(current_player):            #check winner
                print("\033[92m" + "HUMAN WINS :) !" + "\033[0m")
                break

            if board.is_draw():                               #check draw
                print("\033[97m" + "GAME OVER ! Its a Draw." + "\033[0m")
                break

            current_player=2  #AIs turn 

        else:
            best_column, best_score = choose_best_move(board,depth, current_player)

            if best_column is None:
                print("No available moves for the AI!")
                break

            board.make_move(best_column,current_player)       #AI move
            board.display_board()
            print("                                     ")
            print("                                     ")

            if board.check_winner(current_player):            #check winner
                print("\033[92m" + "AI WINS :) !" + "\033[0m")
                break

            if board.is_draw():                               #check draw
                print("\033[97m" + "GAME OVER ! Its a Draw." + "\033[0m")
                break

            current_player=1


  


if __name__ == "__main__": #-----------------to start game directly
    play_game()
#------------------------------------------------------------------

      