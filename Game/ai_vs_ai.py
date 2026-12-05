from board import Board


def watch_game(Agent1, Agent2):
    game = Board()
    current = 1
    while True:
        if current == 1:
            col = Agent1(game, current)
        else:   
            col = Agent2(game, current)
        game.make_move(col, current)
        print("Player", current, "played column", col)
        print()
        game.display_board()
        print()
        if game.check_winner(current):
            print("\033[92m" + "Player " + str(current) + " wins!" + "\033[0m")
            break
        elif game.is_draw():
            print("\033[97m" + "Draw" + "\033[0m")
            break
        current = 1 if current == 2 else 2
