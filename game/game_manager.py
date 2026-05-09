from game.board import Board 
from agents.random_agent import RandomAgent
from agents.human_agent import HumanAgent
from game.constant import PLAYER_O, PLAYER_X, DRAW



class GameManager(): 
   
   def run(self): 
        self.board = Board()
      
        print("choose game Modus \n  1: for Random Agent vs Human Agent or 2:for Random vs Random") 
        x = input()
        x = int(x)

        while x not in [1, 2]: 
            print("invalid Modus")
            print("choose game Modus \n  1: for Random Agent vs Human Agent or 2:for Random vs Random") 
            x = input()
            x = int(x)
           

        if x == 1: 
            agent_x = HumanAgent()
            agent_o = RandomAgent()

        elif x == 2: 
            agent_x = RandomAgent()
            agent_o = RandomAgent()

        print("Start Tic Tac Toe... \n")
        self.board.render()
        
        while  not self.board.is_terminal(): 
            if self.board.current_player == PLAYER_X:
                current_agent = agent_x
                print("Player X turn")
            else: 
                current_agent = agent_o
                print("Player O turn")

            action = current_agent.choose_action(self.board)
            print (f"chosen move: {action}")
            self.board.make_move(action)
            self.board.render()

        print("Game over \n")

        if self.board.winner == PLAYER_X:
            print("PLAYER X wins!")

        elif self.board.winner == PLAYER_O:
            print("PLAYER O wins")

        elif self.board.winner == DRAW :
            print("Draw!")

            




   
   
   
   
