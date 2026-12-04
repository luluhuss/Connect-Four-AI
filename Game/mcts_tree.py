from board import Board
class Node:
    def __init__(self, b, parent=None, move=None, player_move=None):
        self.children = []
        self.untried_moves = b.get_valid_moves()
        self.visits = 0
        self.wins = 0

n = Node(Board(), None, None, 2)
print(n.visits, n.wins, n.untried_moves)