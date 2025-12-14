# 2048 Game

## Description

A command-line implementation of the popular 2048 puzzle game. Players combine numbered tiles by sliding them in four directions (up, down, left, right) to create larger numbers and achieve the highest score possible.

## Objectives

- Implement game logic for a 2D board
- Handle user input and game state management
- Practice working with 2D lists in Python
- Implement tile sliding and merging algorithms

## Game Rules

1. The game is played on a 4x4 grid
2. Two tiles with the number 2 start in random positions
3. Use W/A/S/D to slide tiles up/left/down/right
4. When two tiles with the same number touch, they merge into one with double the value
5. After each move, a new tile (with value 2) appears in a random empty cell
6. The score is the sum of all numbers on the board
7. The game ends when the board is full and no moves are possible

## How to Run

```bash
python Lab_1.py
```

## Controls

- **W** - Move tiles up
- **A** - Move tiles left
- **S** - Move tiles down
- **D** - Move tiles right
- **Q** - Quit the game

## Implementation Details

### Key Functions

- `init()` - Initializes the board with two random 2-tiles
- `displayGame()` - Renders the current board state
- `promptGamerForTheNextMove()` - Handles user input validation
- `addANewTwoToBoard()` - Adds a new 2 to a random empty cell
- `isFull()` - Checks if the board has no empty cells
- `getCurrentScore()` - Calculates the sum of all tiles
- `updateTheBoardBasedOnTheUserMove()` - Executes the move logic
- `merge_shift()` - Helper function for sliding and merging tiles

### Algorithm

The `merge_shift()` function implements the core game logic:
1. Filters out empty cells
2. Merges adjacent identical numbers
3. Fills remaining positions with empty cells

## Example Gameplay

```
+-----+-----+-----+-----+
|     |     |     |     |
+-----+-----+-----+-----+
|     |  2  |     |     |
+-----+-----+-----+-----+
|     |     |     |     |
+-----+-----+-----+-----+
|  2  |     |     |     |
+-----+-----+-----+-----+
Score: 4
Enter one of WASD (move direction) or Q (to quit)
>
```

## Features

- Clean command-line interface
- Input validation
- Score tracking
- Random tile placement
- Game over detection

## Technical Notes

- Uses Python's `random` module for tile placement
- Board represented as a 2D list
- Supports all four directional moves
- Implements proper tile merging rules (each tile merges only once per move)