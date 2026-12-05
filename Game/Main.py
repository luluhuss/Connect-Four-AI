"""
Copyright (CC) 2026 Touqa Anas Taleb Agha ,Lulua Ali Alhussain , Layal Ali Alraddadi 
This software was developed as part of a project for CS1360 course at Imam
Mohammad ibn Saud Islamic University.

Permission is granted to use, copy, and modify this software for educational and non-commercial research purposes only, provided that proper attribution is given to the authors and the university.

Commercial use, sublicensing, or redistribution for profit is prohibited without prior written approval from Imam Mohammad ibn Saud Islamic University.

This program is distributed in the hope that it will be useful, but WITHOUT ANY WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software
"""
from game import play_game
from ai_vs_ai import watch_game
from agents import ab_2, ab_6, ab_10, tree_100, tree_1000, tree_2000

ab_agents = {2: ab_2, 6: ab_6, 10: ab_10}
tree_agents = {100: tree_100, 1000: tree_1000, 2000: tree_2000}




def choose_agent(player_number):
    print()
    print("Player", player_number, "- choose the algorithm:")
    print("1. Alpha-Beta")
    print("2. MCTS")
    algo = int(input("Enter your choice (1 or 2): "))

    if algo == 1:
        depth = int(input("Enter the depth (2, 6, or 10): "))
        return ab_agents[depth]
    else:
        sims = int(input("Enter the number of simulations (100, 1000, or 2000): "))
        return tree_agents[sims]


def main():
    print("---------------------------------")
    print("  Welcome to Connect Four Game   ")
    print("---------------------------------")

    while True:
        print()
        print("Choose a mode to play:")
        print("1. Human vs AI")
        print("2. AI vs AI")
        print("3. Exit")
        choice = int(input("Enter your choice (1, 2, or 3): "))

        if choice == 1:
            play_game()
        elif choice == 2:
            agent1 = choose_agent(1)
            agent2 = choose_agent(2)
            watch_game(agent1, agent2)
        else:
            print("Exiting the game. Goodbye!")
            break


if __name__ == "__main__":
    main()
