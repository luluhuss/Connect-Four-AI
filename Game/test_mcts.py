from board import Board
from utils import random_game
import alphabeta
from alphabeta import choose_best_move
from mcts_tree import mcts_search
import copy , random , time
from agents import ab_2, ab_6, ab_10, tree_100, tree_1000, tree_2000

b = Board()

def best_move(b,player,simulations):
    Score_of_col ={}
    move= b.get_valid_moves()
    for col in move:
         Test_board = copy.deepcopy(b)
         Test_board.make_move(col,player)
         if Test_board.check_winner(player):
                Score_of_col[col] = simulations
                continue    
         if Test_board.is_draw():
                Score_of_col[col] = 0
                continue
         win =0
         for _ in range(simulations):  
           game_copy = copy.deepcopy(Test_board)
           result_game = random_game(game_copy, 1 if player == 2 else 2)
           if result_game == player:
               win +=1
         Score_of_col[col] = win
         win =0
    best_col = max(Score_of_col, key=Score_of_col.get)
    return best_col


def play_game_ai(Agent1, Agent2):
    game = Board()
    current = 1
    move =0
    start = time.time()
    while True:
        if current == 1:
           col = Agent1(game, current)
        else:
           col = Agent2(game, current)
        game.make_move(col, current)
        move += 1
        if(game.check_winner(current)):
            return current,move,time.time()-start
        elif(game.is_draw()):
             return 0,move,time.time()-start
        current = 1 if current == 2 else 2

def run_games(Agent1 , Agent2 , Num_of_games):
    Agent1_wins = 0
    Agent2_wins = 0
    Draws = 0
    Sum_Time=0
    for i in range(Num_of_games):
        if(i%2==0):
            winner, moves, elapsed = play_game_ai(Agent1, Agent2)
            if winner == 1:
                Agent1_wins += 1    
            if winner == 2:
                 Agent2_wins += 1 
            if winner == 0:
                 Draws += 1 
            Sum_Time+=elapsed
        else:
            winner, moves, elapsed = play_game_ai(Agent2, Agent1)
            if winner == 2:
                 Agent1_wins += 1                  
            if winner == 1:
                 Agent2_wins += 1 
            if winner == 0:
                 Draws += 1 
            Sum_Time+=elapsed
    return Agent1_wins, Agent2_wins, Draws, Sum_Time/Num_of_games

if __name__ == "__main__":
    pairs_c = [
    ("AB 2 vs Tree 1000", ab_2, tree_1000),
    ("AB 6 vs Tree 1000", ab_6, tree_1000),
    ("AB 10 vs Tree 1000", ab_10, tree_1000),
]
    for name, agent_a, agent_b in pairs_c:                
        a1, a2, d, t = run_games(agent_a, agent_b, 10)      
        print(name + ":", a1, a2, d, t)
        with open("results_c.txt", "a") as f:            
            f.write(name + ": " + str(a1) + " " + str(a2) + " " + str(d) + " " + str(t) + "\n")

