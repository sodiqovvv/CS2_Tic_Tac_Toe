import math
import random

class TicTacToeGame:
    def __init__(self):
        self.board = [' ' for _ in range(9)]
        self.current_winner = None

    def print_board(self):
        for row in [self.board[i*3:(i+1)*3] for i in range(3)]:
            print('| ' + ' | '.join(row) + ' |')

    @staticmethod
    def print_board_nums():
        number_board = [[str(i) for i in range(j*3, (j+1)*3)] for j in range(3)]
        for row in number_board:
            print('| ' + ' | '.join(row) + ' |')

    def available_moves(self):
        return [i for i, spot in enumerate(self.board) if spot == ' ']

    def empty_squares(self):
        return ' ' in self.board

    def num_empty_squares(self):
        return self.board.count(' ')

    def make_move(self, square, letter):
        if self.board[square] == ' ':
            self.board[square] = letter
            if self.winner(square, letter):
                self.current_winner = letter
            return True
        return False

    def winner(self, square, letter):
        # check row
        row_ind = square // 3
        row = self.board[row_ind*3 : (row_ind + 1)*3]
        if all([spot == letter for spot in row]):
            return True
        # check column
        col_ind = square % 3
        column = [self.board[col_ind+i*3] for i in range(3)]
        if all([spot == letter for spot in column]):
            return True
        # check diagonals
        if square % 2 == 0:
            diagonal1 = [self.board[i] for i in [0, 4, 8]]
            if all([spot == letter for spot in diagonal1]):
                return True
            diagonal2 = [self.board[i] for i in [2, 4, 6]]
            if all([spot == letter for spot in diagonal2]):
                return True
        return False

def minimax(state, player, max_player):
    if state.current_winner == max_player:
        return {'position': None, 'score': 1 * (state.num_empty_squares() + 1)}
    elif state.current_winner != max_player and state.current_winner is not None:
        return {'position': None, 'score': -1 * (state.num_empty_squares() + 1)}
    elif not state.empty_squares():
        return {'position': None, 'score': 0}

    if player == max_player:
        best = {'position': None, 'score': -math.inf}
    else:
        best = {'position': None, 'score': math.inf}

    for possible_move in state.available_moves():
        state.make_move(possible_move, player)
        sim_score = minimax(state, 'O' if player == 'X' else 'X', max_player)

        # undo move
        state.board[possible_move] = ' '
        state.current_winner = None
        sim_score['position'] = possible_move

        if player == max_player:
            if sim_score['score'] > best['score']:
                best = sim_score
        else:
            if sim_score['score'] < best['score']:
                best = sim_score
    return best

class MatchManager:
    def __init__(self, mode, best_of):
        self.mode = mode # 'User vs AI', 'User vs User', 'AI vs AI'
        self.best_of = best_of # 3 or 5
        self.rounds_to_win = (best_of // 2) + 1
        self.scores = {'X': 0, 'O': 0}
        self.ties = 0
        self.current_round = 1
        self.game = TicTacToeGame()
        self.winner = None
        self.history = []

    def reset_round(self):
        self.game = TicTacToeGame()

    def record_round_result(self, winner):
        if winner:
            self.scores[winner] += 1
            self.history.append(winner)
        else:
            self.ties += 1
            self.history.append('Tie')

        if self.scores['X'] >= self.rounds_to_win:
            self.winner = 'X'
        elif self.scores['O'] >= self.rounds_to_win:
            self.winner = 'O'
        elif len(self.history) >= self.best_of:
             if self.scores['X'] > self.scores['O']:
                 self.winner = 'X'
             elif self.scores['O'] > self.scores['X']:
                 self.winner = 'O'
             else:
                 self.winner = 'Tie'

        self.current_round += 1
        return self.winner

    def get_score_string(self):
        if self.winner == 'X':
            return f"{self.scores['X']}-{self.scores['O']}"
        else:
            return f"{self.scores['O']}-{self.scores['X']}"
