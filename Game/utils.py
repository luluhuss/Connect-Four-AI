import random 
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
