import numpy as np
from game.constant import BOARD_COLUMNS, BOARD_ROWS

class Board : 
    def __init__(self, p1, p2):
        self.board = np.zeros((BOARD_ROWS, BOARD_COLUMNS))
        self.player1 = p1
        self.player2 = p2
        self.isEnd = False 
        self.boardHash = None 

        self.playerSymbol = 1

    def getHash (self):
        self.boardHash = str (self.board.reshape(BOARD_COLUMNS*BOARD_ROWS))
        return self.boardHash
    
    def winner(self):

        for i in range(BOARD_ROWS):
            if sum(self.board[i,:])==3:
                self.isEnd = True
                return 1
            if sum(self.board[i,:]) == -3: 
                self.isEnd = True 
                return -1
            
        for i in range(BOARD_COLUMNS): 
            if sum(self.board[:,i]) == 3: 
                self.isEnd = True 
                return 1
            
            if sum(self.board[:,i]) == -3:
                self.isEnd = True
                return -1 
     
        diag_sum1 = sum([self.board[i , i] for i in range(BOARD_COLUMNS)])
        diag_sum2 = sum([self.board[i , BOARD_COLUMNS -i -1] for i in range(BOARD_COLUMNS)])
        diag_sum = max (diag_sum1 , diag_sum2)

        if diag_sum == 3: 
            self.isEnd = True
            return 1
        if diag_sum == -3:
            self.isEnd = True 
            return -1

        #tie
        #no av position
        if len(self.availablePositions()) == 0: 
            self.isEnd = True
            return 0 
        
        self.isEnd = False
        return None
    
    
    def availablePositions(self): 
        positions = []
        for i in range(BOARD_ROWS):
            for j in range(BOARD_COLUMNS): 
                if self.board[i, j]== 0:
                    positions.append((i,j)) 

        return positions
    
    def updateState(self, position): 
        self.board[position]= self.playerSymbol
        #switch player
        self.playerSymbol = -1 if self.playerSymbol == 1 else 1 

    
    """def giveReward(self): 
        result = self.winner()
        #backpropagate reward
        if result ==1: 
            self.player1.feedReward(1)
            self.player2.feedReward(0)

        elif result == -1: 
            self.player1.feedReward(1)
            self.player2.feedReward(0)

        else: 
            self.player1.feedReward(0.1)
            self.player2.feedReward(0.5)

    """

    def reset(self):
        self.board = np.zeros((BOARD_ROWS, BOARD_COLUMNS))
        self.boardHash = None
        self.isEnd = False
        self.playerSymbol = 1




