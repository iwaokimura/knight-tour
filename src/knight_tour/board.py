"""
Board representation and operations for knight tour problem.
"""

from typing import List, Tuple, Set
from dataclasses import dataclass


@dataclass
class Cell:
    """Represents a cell on the board."""
    row: int
    col: int

    def __hash__(self):
        return hash((self.row, self.col))

    def __eq__(self, other):
        if isinstance(other, Cell):
            return self.row == other.row and self.col == other.col
        return False

    def __lt__(self, other):
        """For sorting cells."""
        if self.row != other.row:
            return self.row < other.row
        return self.col < other.col

    def to_tuple(self) -> Tuple[int, int]:
        return (self.row, self.col)


class Board:
    """Represents a chess board with arbitrary dimensions."""

    def __init__(self, rows: int, cols: int):
        """
        Initialize a board.

        Args:
            rows: Number of rows
            cols: Number of columns
        """
        self.rows = rows
        self.cols = cols
        self._cells = {(r, c): Cell(r, c) for r in range(rows) for c in range(cols)}

    def is_valid_cell(self, row: int, col: int) -> bool:
        """Check if a cell is within board bounds."""
        return 0 <= row < self.rows and 0 <= col < self.cols

    def get_cell(self, row: int, col: int) -> Cell:
        """Get a cell by coordinates."""
        if not self.is_valid_cell(row, col):
            raise ValueError(f"Cell ({row}, {col}) is out of bounds")
        return self._cells[(row, col)]

    def get_all_cells(self) -> List[Cell]:
        """Get all cells on the board."""
        return [self._cells[(r, c)] for r in range(self.rows) for c in range(self.cols)]

    def get_neighbors(self, cell: Cell, move_pattern: List[Tuple[int, int]]) -> List[Cell]:
        """
        Get valid neighbors of a cell given a movement pattern.

        Args:
            cell: The cell to get neighbors for
            move_pattern: List of (delta_row, delta_col) tuples

        Returns:
            List of valid neighbor cells
        """
        neighbors = []
        for dr, dc in move_pattern:
            new_row, new_col = cell.row + dr, cell.col + dc
            if self.is_valid_cell(new_row, new_col):
                neighbors.append(self.get_cell(new_row, new_col))
        return neighbors

    def visualize(self, path: List[Tuple[int, int]]) -> str:
        """
        Visualize a path on the board.

        Args:
            path: List of (row, col) tuples representing the path

        Returns:
            String representation of the board with numbered path
        """
        board_map = [[f"{r}{c}" for c in range(self.cols)] for r in range(self.rows)]

        # Create position to step mapping
        pos_to_step = {pos: i for i, pos in enumerate(path)}

        # Create a grid with enough space for 3-digit numbers
        lines = []
        for r in range(self.rows):
            row_str = ""
            for c in range(self.cols):
                if (r, c) in pos_to_step:
                    step_num = pos_to_step[(r, c)]
                    row_str += f"{step_num:4d}"
                else:
                    row_str += "   -"
            lines.append(row_str)

        return "\n".join(lines)

    def __repr__(self) -> str:
        return f"Board({self.rows}x{self.cols})"
