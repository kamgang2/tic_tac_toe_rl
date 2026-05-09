import random


class RandomAgent:

    def choose_action(self, board):

        legal_moves = board.get_legal_moves()

        return random.choice(legal_moves)