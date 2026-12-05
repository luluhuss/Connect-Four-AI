from board import Board
from mcts_tree import mcts_search
from alphabeta import choose_best_move
from agents import ab_2, ab_6, ab_10, tree_100, tree_1000, tree_2000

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
        game.display_board()
        print()
        if game.check_winner(current):
            print("\033[92m" + "Player " + str(current) + " wins!" + "\033[0m")
            break
        elif game.is_draw():
            print("\033[97m" + "Draw" + "\033[0m")
            break
        current = 1 if current == 2 else 2
watch_game(ab_6, tree_1000)