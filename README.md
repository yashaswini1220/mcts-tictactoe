# Tic-Tac-Toe AI using Monte Carlo Tree Search (MCTS)

## 📌 Project Overview

This project implements a Tic-Tac-Toe game where a human player competes against an Artificial Intelligence (AI) agent powered by the Monte Carlo Tree Search (MCTS) algorithm. The AI evaluates possible moves through simulation and selects the most promising action based on statistical outcomes.

The project demonstrates the application of game-search algorithms and decision-making techniques in Artificial Intelligence.

---

## 🎯 Features

- Human vs AI gameplay
- AI powered by Monte Carlo Tree Search (MCTS)
- Efficient game state evaluation
- Console-based interactive interface
- Object-Oriented Python implementation
- Easy to understand and extend

---

## 🛠️ Technologies Used

- Python 3
- NumPy
- Monte Carlo Tree Search (MCTS)
- Object-Oriented Programming (OOP)

---

## 📂 Project Structure

```text
mcts-tictactoe/
│
├── tictactoe.py        # Tic-Tac-Toe game logic
├── mcts.py             # Monte Carlo Tree Search implementation
├── play.py             # Main game execution file
├── requirements.txt    # Project dependencies
├── README.md           # Project documentation
└── .gitignore          # Files ignored by Git
```

---

## ⚙️ Installation

### Clone the Repository

```bash
git clone https://github.com/yourusername/mcts-tictactoe.git
cd mcts-tictactoe
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Running the Project

Run the following command:

```bash
python play.py
```

---

## 🎮 How to Play

1. Start the game using `play.py`.
2. Enter your move coordinates when prompted.
3. The AI will calculate its best move using MCTS.
4. Continue until:
   - You win
   - AI wins
   - The game ends in a draw

Example Input:

```text
Enter row: 1
Enter column: 2
```

---

## 🧠 Monte Carlo Tree Search (MCTS)

The AI follows four major phases:

### 1. Selection
Selects the most promising node based on previous simulations.

### 2. Expansion
Adds new child nodes representing possible moves.

### 3. Simulation
Performs random play-outs from the selected node.

### 4. Backpropagation
Updates node statistics using simulation results.

This process is repeated multiple times to determine the optimal move.

---

## 📈 Learning Outcomes

Through this project, the following concepts are demonstrated:

- Artificial Intelligence fundamentals
- Search Algorithms
- Game Tree Exploration
- Monte Carlo Simulation
- Decision Making Under Uncertainty
- Python Programming
- Object-Oriented Design

---

## 🚀 Future Enhancements

- Graphical User Interface (GUI)
- Adjustable AI difficulty levels
- Multiplayer mode
- Performance optimization
- Support for larger board games

---

## 📷 Sample Gameplay

```text
X | O | X
---------
O | X |
---------
  | O |

AI is thinking...
AI chose position (2, 0)
```

---

## 👨‍💻 Author

**Yashaswini**

GitHub: https://github.com/yashaswini1220/

---

## 📜 License

This project is developed for educational and learning purposes.