# Tic-Tac-Toe AI — Minimax Algorithm
**Course:** CS3081 Artificial Intelligence — Spring 2026  
**Instructor:** Dr. Naila Marir  
**Name:** Farah  
**Student ID:** [your ID here]

---

## Description
This project implements an unbeatable Tic-Tac-Toe AI using the Minimax algorithm.
The AI always plays optimally — the best a human can achieve is a tie.

---

## How It Works

### Functions Implemented
- **player()** — determines whose turn it is by counting X and O on the board
- **actions()** — returns all empty cells as possible moves
- **result()** — returns a new board after a move using deep copy
- **winner()** — checks all rows, columns, and diagonals for a winner
- **terminal()** — returns True if the game is over
- **utility()** — returns 1 for X win, -1 for O win, 0 for tie
- **minimax()** — returns the optimal move for the current player

### Minimax Algorithm
- X is the maximizing player (wants score = 1)
- O is the minimizing player (wants score = -1)
- The algorithm recursively explores all possible game states
- It chooses the move that leads to the best guaranteed outcome

---

## Challenges
- Understanding how to use deep copy to avoid modifying the original board
- Implementing the recursive minimax with max_value() and min_value() helper functions
- Making sure the terminal and winner functions correctly handle all win conditions

---

## Results
- The AI is unbeatable — testing showed it either wins or ties every game
- Human player was never able to beat the AI