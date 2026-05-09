import numpy as np 
from .constant import BOARD_COLUMNS, BOARD_ROWS, EMPTY, PLAYER_O, PLAYER_X, DRAW

class Board : 
    def __init__(self):
        self.reset()

    def reset(self):
        self.board = np.zeros((BOARD_ROWS, BOARD_COLUMNS), dtype= int)
        self.current_player = PLAYER_X
        self.winner = None
        self.game_over = False

    def get_state(self):

        return tuple(self.board.flatten())
    
    def get_legal_moves(self) -> list[tuple[int, int]]:

        legal_moves = []

        for row in range(BOARD_ROWS):
            for col in range(BOARD_COLUMNS):
                if self.board[row , col] == EMPTY:
                    legal_moves.append((row, col))

        return legal_moves
    
    def make_move(self, position: tuple[int, int]) -> bool: 
        row , col = position
        if self.game_over: 
            raise ValueError("Game is over")
        
        if row < 0 or row >= BOARD_ROWS:
            raise ValueError ("Invalid board position.")
        
        if col < 0 or col >= BOARD_COLUMNS:
            raise ValueError ("Invalid board position.")
        
        if self.board[row , col] != EMPTY:
            raise ValueError("Position already occupied.")
        
        self.board[row , col] = self.current_player

        winner = self.check_winner()

        if winner is not None: 
            self.winner = winner
            self.game_over = True

        elif self.is_draw():
            self.winner= DRAW
            self.game_over = True
        
        if not self.game_over:
            self.switch_player()

        return True
    
    def check_winner(self): 
        for i in range(BOARD_ROWS):
            if np.sum(self.board[i,:])==3:
                return PLAYER_X
            if np.sum(self.board[i,:]) == -3: 
                return PLAYER_O
            
        for i in range(BOARD_COLUMNS): 
            if np.sum(self.board[:,i]) == 3: 
                return PLAYER_X
            
            if np.sum(self.board[:,i]) == -3:
                return PLAYER_O
     
        diag_sum1 = np.sum([self.board[i , i] for i in range(BOARD_COLUMNS)])
        diag_sum2 = np.sum([self.board[i , BOARD_COLUMNS -i -1] for i in range(BOARD_COLUMNS)])
        
        if diag_sum1 == 3: 
            return PLAYER_X
        if diag_sum1 == -3:
            return PLAYER_O
        if diag_sum2 == 3: 
            return PLAYER_X
        if diag_sum2 == -3:
            return PLAYER_O
        return None

    def is_draw(self):
        return(
            len(self.get_legal_moves()) == 0 
            and self.check_winner() is None
        )
    
    def is_terminal(self): 
        return self.game_over
    
    def switch_player(self):
        self.current_player  *= -1

    def render(self):

        symbols = {
            PLAYER_X: "X",
            PLAYER_O: "O",
            EMPTY   : "."
        }

        print()

        for row in range(BOARD_ROWS): 
        
            row_values = self.board[row]

            print(
                " ".join(symbols[int(value)] for value in row_values)
            )

        print()

    def __str__(self):
        
        symbols = {
            PLAYER_X: "X",
            PLAYER_O: "O", 
            EMPTY   : "."
        }
        rows = []

        for row in range(BOARD_ROWS):
            
            rows_values = self.board[row]

            row_string = " ".join(
                symbols[int(value)] for value in rows_values
            )

            rows.append(row_string)

        return "\n".join(rows)

        
    