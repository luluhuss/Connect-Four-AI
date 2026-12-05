from board import Board
from utils import random_game
import math , time , copy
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
def mcts_search(board,player,simulation):
   root = Node(copy.deepcopy(board), None, None, 3 - player)
   for _ in range(simulation):
      node = root 
      while not node.untried_moves and node.children:
          node = node.select_child()
      if node.untried_moves and not node.board.check_winner(node.player_move) and not node.board.is_draw():
          node = node.expend()
      result = node.simulate()
      node.backpropagate(result)
   return max(root.children, key=lambda c: c.visits).move
def tree_100(b, player):
    return mcts_search(b, player, 100)
def tree_2000(b, player):
    return mcts_search(b, player, 2000)
def tree_1000(b, player):
    return mcts_search(b, player, 1000)

