import numpy as np

class TicTacToe:
    def __init__(self):
        self.board = np.full((3,3), " ")  # Empty board
        self.current_winner = None

    def print_board(self):
        for row in self.board:
            print("|".join(row))
        print()

    def available_moves(self):
        return [(i, j) for i in range(3) for j in range(3) if self.board[i,j] == " "]

    def make_move(self, square, letter):
        if self.board[square] == " ":
            self.board[square] = letter
            if self.winner(square, letter):
                self.current_winner = letter
            return True
        return False

    def winner(self, square, letter):
        row_ind, col_ind = square
        # Check row
        if all(self.board[row_ind, :] == letter):
            return True
        # Check column
        if all(self.board[:, col_ind] == letter):
            return True
        # Check diagonals
        if row_ind == col_ind and all([self.board[i,i]==letter for i in range(3)]):
            return True
        if row_ind + col_ind == 2 and all([self.board[i,2-i]==letter for i in range(3)]):
            return True
        return False

    def is_full(self):
        return " " not in self.board
