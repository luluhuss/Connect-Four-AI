from alphabeta import choose_best_move
from mcts_tree import mcts_search

def ab_6(b, player):
    return choose_best_move(b, 6, player)[0]
def ab_2(b, player):
    return choose_best_move(b, 2, player)[0]
def ab_10(b, player):
    return choose_best_move(b, 10, player)[0]

def tree_100(b, player):
    return mcts_search(b, player, 100)
def tree_1000(b, player):
    return mcts_search(b, player, 1000)
def tree_2000(b, player):
    return mcts_search(b, player, 2000)