# Knight Tour Problem Solver

A Python program to solve the generalized knight tour problem using Google OR-Tools.

## Features

- **Customizable Movement Patterns**: Define knight movement rules (standard L-shaped or custom)
- **Two Modes**:
  - **Hamiltonian Path Mode**: Each cell visited exactly once
  - **General Path Mode**: Cells can be visited multiple times
- **All Solutions**: Finds and enumerates all valid solutions
- **Visualization**: ASCII board visualization with tour paths
- **Flexible Board Size**: Works with any rectangular board (8x5 example included)

## Installation

### Prerequisites
- Python 3.10+
- `uv` package manager ([install uv](https://docs.astral.sh/uv/))

### Setup

```bash
# Clone or navigate to the project directory
cd knight_tour

# Create virtual environment and install dependencies
uv sync

# Activate virtual environment (optional, uv handles this)
source .venv/bin/activate  # Unix/macOS
# or
.venv\Scripts\activate  # Windows
```

## Usage

### Command Line

```bash
# Basic usage: 8x5 board, Hamiltonian path, standard knight moves
uv run knight-tour --rows 8 --cols 5

# Custom board size
uv run knight-tour --rows 6 --cols 6

# Allow cells to be visited multiple times
uv run knight-tour --rows 8 --cols 5 --allow-revisit

# Custom movement pattern (delta offsets)
uv run knight-tour --rows 8 --cols 5 --moves "(2,1),(1,2),(2,-1),(1,-2),(-2,1),(-1,2),(-2,-1),(-1,-2)"

# Verbose output showing all solutions
uv run knight-tour --rows 5 --cols 5 --verbose

# Limit number of solutions shown
uv run knight-tour --rows 6 --cols 6 --max-solutions 10
```

### Python API

```python
from knight_tour import KnightTourSolver, Board

# Create a board
board = Board(rows=8, cols=5)

# Create solver (Hamiltonian path mode)
solver = KnightTourSolver(board, allow_revisit=False)

# Find all solutions
solutions = solver.find_all_solutions()

print(f"Found {len(solutions)} solution(s)")

# Print first solution
if solutions:
    board.visualize(solutions[0])
```

## Project Structure

```
knight_tour/
├── pyproject.toml           # Project configuration
├── README.md                # This file
├── src/knight_tour/
│   ├── __init__.py
│   ├── board.py            # Board definition and operations
│   ├── knight.py           # Knight movement patterns
│   ├── solver.py           # OR-Tools solver implementation
│   ├── visualizer.py       # Board visualization
│   └── main.py             # CLI interface
└── tests/
    └── test_knight_tour.py # Unit tests
```

## Examples

### Example 1: 8x5 Hamiltonian Path

```bash
uv run knight-tour --rows 8 --cols 5 --verbose
```

Output:
```
Board: 8 rows x 5 columns
Mode: Hamiltonian Path (each cell visited exactly once)
Movement: Standard 8-directional knight moves
Starting position: (0, 0)

Searching for solutions...
Found 3 solution(s)

Solution 1:
  0  1  2  3  4
  5  6  7  8  9
 10 11 12 13 14
 ...
```

### Example 2: Allow Revisits

```bash
uv run knight-tour --rows 5 --cols 5 --allow-revisit
```

## Performance

The solver uses Google OR-Tools with:
- Constraint Programming (CP-SAT)
- Graph theory algorithms
- Efficient pruning strategies

Performance depends on:
- Board size (larger = exponentially harder)
- Movement pattern complexity
- Revisit restrictions (Hamiltonian is NP-hard)

## License

MIT License

## References

- [Google OR-Tools Documentation](https://developers.google.com/optimization)
- [Knight's Tour Problem](https://en.wikipedia.org/wiki/Knight%27s_tour)
