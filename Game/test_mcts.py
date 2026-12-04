from board import Board
import copy
import random

b = Board()
def random_game(b,current):
 while True:
    move = random.choice(b.get_valid_moves())
    b.make_move(move,current)
    #b.display_board()
    if b.check_winner(current):
        return current
    elif b.is_draw():
        return 0
    if current == 1:
        current = 2
    else:
        current = 1
win1 =0
wint2 =0
draw =0
for i in range(100):
  x = random_game(copy.deepcopy(b), 2)
  if x == 1:
        win1 +=1
  elif x == 2:
        wint2 +=1
  else:
        draw +=1
#print(f"Player 1 wins: {win1}")
#print(f"Player 2 wins: {wint2}")
#print(f"Draws: {draw}")
def best_move(b,player):
    move= b.get_valid_moves()
    first = move[0]
    Test_board = copy.deepcopy(b)
    Test_board.make_move(first,player)
    b.display_board()
    print("Test")
    Test_board.display_board()
    
best_move(b,1)