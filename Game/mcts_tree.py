from board import Board
from utils import random_game
import math
import copy
class Node:
    C= 1.41
    def __init__(self, b, parent=None, move=None, player_move=None):
        self.parent = parent
        self.children = []
        self.untried_moves = b.get_valid_moves()
        self.visits = 0
        self.wins = 0
        self.board = b
        self.move = move
        self.player_move = player_move

    def select_child(self):
        return max(self.children, key=lambda c: (c.wins / c.visits) + self.C * math.sqrt(math.log(self.visits) / c.visits))
    
    def expend(self):
        move = self.untried_moves.pop()
        new_board = copy.deepcopy(self.board)
        new_board.make_move(move, 3-self.player_move)
        child_node = Node(new_board, parent=self, move=move, player_move=3 - self.player_move)
        self.children.append(child_node)
        return child_node
    def simulate(self):
        if self.board.check_winner(self.player_move):
            return self.player_move
        if self.board.is_draw():
            return 0
        copy_board = copy.deepcopy(self.board)
        result = random_game(copy_board, 3 - self.player_move)
        return result
    def backpropagate(self, result):
        node = self
        while node is not None:
            node.visits += 1
            if result == node.player_move:
                node.wins += 1
            node = node.parent
root = Node(Board(), None, None, 2)
child = root.expend()
result = child.simulate()
child.backpropagate(result)
print(result, child.visits, child.wins, root.visits, root.wins)