from game.constant import  BOARD_COLUMNS, BOARD_ROWS
from agents.base_agent import BaseAgent

class HumanAgent(BaseAgent): 

    def choose_action(self, board): 

        while True: 

            try : 
                print("\n Enter row and Column (0-2): ")

                x,y = input().split()
                x = int(x)
                y = int(y)

                if not (0 <= x < BOARD_ROWS and 0 <= y < BOARD_COLUMNS):
                    print("Move out of Table")
                    continue

                if(x,y) not in board.get_legal_moves():
                    print("Cell already occupied!")
                    continue

                return (x,y)
            
            except ValueError: 
                print("Invalid input format!")