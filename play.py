import copy
from tictactoe import TicTacToe
from mcts import MCTSNode, mcts

game = TicTacToe()
player_letter = "X"  # Human
ai_letter = "O"

game.print_board()

while not game.current_winner and not game.is_full():
    # Human move
    move = input("Enter your move (row,col) 0-2: ")
    row, col = map(int, move.split(","))
    if not game.make_move((row,col), player_letter):
        print("Invalid move. Try again.")
        continue
    game.print_board()

    if game.current_winner or game.is_full():
        break

    # AI move
    print("AI is thinking...")
    root = MCTSNode(copy.deepcopy(game))
    ai_move = mcts(root, iterations=500, player=ai_letter)
    game.make_move(ai_move, ai_letter)
    game.print_board()

if game.current_winner == player_letter:
    print("You won!")
elif game.current_winner == ai_letter:
    print("AI won!")
else:
    print("It's a tie!")
