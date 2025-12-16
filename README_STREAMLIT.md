# 🔢 Sudoku Solver - Streamlit Version

An interactive Sudoku puzzle solver using backtracking algorithm with a beautiful web interface.

## Features

- 🎯 **Interactive Grid** - Click and type to enter numbers
- 🧠 **Backtracking Algorithm** - Efficient puzzle solving
- 🎲 **Example Puzzles** - Try easy, medium, and hard puzzles
- 💾 **Save State** - Save your progress while entering puzzles
- 📊 **Progress Tracking** - See filled vs empty cells
- 📝 **Text View** - View board in traditional text format
- 🎨 **Color Coding** - Original numbers in bold, solutions in blue

## How to Run

### Prerequisites
```bash
pip install streamlit numpy
```

### Run the App
```bash
streamlit run streamlit_sudoku_solver.py
```

## How to Use

### Entering a Puzzle
1. Click on any empty cell
2. Type a number (1-9) to fill it
3. Press backspace/delete to clear a cell
4. Click "Save Current State" to lock in your entries

### Solving
1. Enter your puzzle (or load an example)
2. Click "🧠 Solve Sudoku"
3. Watch the solution appear instantly!
4. Original numbers stay **bold**, solutions appear in **blue**

### Example Puzzles
- **Easy Puzzle**: Good for beginners
- **Medium Puzzle**: Moderate difficulty
- **Hard Puzzle**: Challenging with fewer clues

## Sudoku Rules

### The Basics
- Fill 9×9 grid with digits 1-9
- Each **row** must contain 1-9 (no repeats)
- Each **column** must contain 1-9 (no repeats)
- Each **3×3 box** must contain 1-9 (no repeats)

### The Goal
Fill every empty cell following all the rules above!

## Algorithm Explained

### Backtracking Algorithm
The solver uses a recursive backtracking approach:

1. **Find empty cell** - Scan for the first empty position
2. **Try numbers 1-9** - Test each number in that cell
3. **Check validity** - Verify number doesn't violate rules
4. **Recursively solve** - Move to next empty cell
5. **Backtrack if stuck** - Undo and try different number

This algorithm guarantees finding a solution if one exists!

### Time Complexity
- **Best case**: O(1) - Already solved
- **Average case**: O(9^m) where m = empty cells
- **Worst case**: O(9^81) - Checks all possibilities

The algorithm is optimized with early pruning - it stops trying invalid paths immediately.

## Tips for Playing

💡 **Start simple**: Try the easy puzzle first to understand the interface

💡 **Use Save State**: Lock in your entries before solving

💡 **Learn patterns**: Study how the solver fills the grid

💡 **Create your own**: Enter puzzles from newspapers or online

## Files Included

- `streamlit_sudoku_solver.py` - Main Streamlit application
- `sudoku_solver.py` - Original Pygame version with visualization
- `README_STREAMLIT.md` - This file

## Original Version

The original version uses Pygame for visualization:
```bash
python sudoku_solver.py
```

This shows the solving process with animated cell filling.

## Common Sudoku Strategies

### For Humans
1. **Scanning**: Look for numbers that can only go in one place
2. **Elimination**: Remove possibilities row by row
3. **Naked Singles**: Cells with only one possible number
4. **Hidden Singles**: Number can only go in one cell in a unit

### For the Algorithm
The backtracking algorithm tries all possibilities systematically, making it foolproof but different from human strategies.

## Puzzle Difficulty

Difficulty depends on:
- **Number of givens**: More clues = easier
- **Clue placement**: Spread affects solving path
- **Required techniques**: Some puzzles need advanced logic

Our example puzzles:
- **Easy**: ~36-40 givens
- **Medium**: ~28-32 givens
- **Hard**: ~22-25 givens

## Fun Facts

- 🎲 There are 6,670,903,752,021,072,936,960 possible valid Sudoku grids!
- 🌍 Sudoku became popular worldwide in 2005
- 🧩 A proper Sudoku has exactly one solution
- ⚡ The world record for solving is under 2 minutes!

Enjoy solving Sudoku! 🔢
