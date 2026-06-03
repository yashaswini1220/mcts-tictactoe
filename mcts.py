import random
import copy

class MCTSNode:
    def __init__(self, state, parent=None):
        self.state = state  # TicTacToe object
        self.parent = parent
        self.children = []
        self.visits = 0
        self.wins = 0

def mcts(root, iterations, player):
    for _ in range(iterations):
        node = root
        state = copy.deepcopy(root.state)

        # Selection
        while node.children:
            node = max(node.children, key=lambda c: c.wins / (c.visits + 1e-6) + (2*(2*(c.visits)**0.5)/(c.visits+1e-6)))
            state.make_move(random.choice(state.available_moves()), player)

        # Expansion
        if not state.current_winner and state.available_moves():
            for move in state.available_moves():
                new_state = copy.deepcopy(state)
                new_state.make_move(move, player)
                node.children.append(MCTSNode(new_state, parent=node))

        # Simulation
        sim_state = copy.deepcopy(state)
        sim_player = player
        while not sim_state.current_winner and sim_state.available_moves():
            move = random.choice(sim_state.available_moves())
            sim_state.make_move(move, sim_player)
            sim_player = "O" if sim_player=="X" else "X"

        # Backpropagation
        result = sim_state.current_winner
        while node:
            node.visits += 1
            if result == player:
                node.wins += 1
            node = node.parent

    # Choose best move
    best_child = max(root.children, key=lambda c: c.wins / (c.visits + 1e-6))
    for i in range(3):
        for j in range(3):
            if root.state.board[i,j] != best_child.state.board[i,j]:
                return (i,j)
