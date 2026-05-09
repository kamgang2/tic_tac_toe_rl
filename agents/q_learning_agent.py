from agents.base_agent import BaseAgent

class QlearningAgent(BaseAgent):

    def __init__(self, epsi, alpha, gamma):
        self.q_table = {} # learned experience
        self.epsilon = epsi #exploration prob
        self.alpha = alpha   #learning rate 
        self.gamma = gamma  #future reward importance 

    def choose_action(self, board): 
        state = board.get_state()
        legal_moves = board.get_legal_moves()

        self.q_table[state]={
            move: 0.0 
            for move in legal_moves
        }
