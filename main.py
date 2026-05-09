from game.board import Board 
from agents.random_agent import RandomAgent
from agents.human_agent import HumanAgent
from game.constant import PLAYER_O, PLAYER_X, DRAW


def main():
   board = Board()
   agent_x = HumanAgent()
   agent_o = RandomAgent()
   
   print("Start Tic Tac Toe... \n")
   board.render()
   

   while  not board.is_terminal(): 
      if board.current_player == PLAYER_X:
         current_agent = agent_x
         print("Player X turn")
      else: 
         current_agent = agent_o
         print("Player O turn")

      action = current_agent.choose_action(board)
      print (f"chosen move: {action}")
      board.make_move(action)
      board.render()

   print("Game over \n")

   if board.winner == PLAYER_X:
      print("PLAYER X wins!")

   if board.winner == PLAYER_O:
      print("PLAYER O wins")

   elif board.winner == DRAW :
      print("Draw!")



if __name__ == "__main__": 
   main()