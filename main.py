
from game.game_manager import GameManager
from agents.random_agent import RandomAgent
from agents.human_agent import HumanAgent
from game.constant import PLAYER_O, PLAYER_X, DRAW


def main():
   manager = GameManager()
   manager.run()

   



if __name__ == "__main__": 
   main()