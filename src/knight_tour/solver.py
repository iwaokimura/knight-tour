"""
Solver for knight tour problem using Google OR-Tools.
"""

from typing import List, Tuple, Optional, Set
import time
from ortools.sat.python import cp_model
from .board import Board, Cell
from .knight import KnightMoves


class KnightTourSolver:
    """Solves the knight tour problem using constraint programming."""

    def __init__(
        self,
        board: Board,
        move_pattern: Optional[List[Tuple[int, int]]] = None,
        allow_revisit: bool = False,
        verbose: bool = False,
    ):
        """
        Initialize the solver.

        Args:
            board: The board to solve on
            move_pattern: Knight movement pattern (defaults to standard moves)
            allow_revisit: Whether cells can be visited multiple times
            verbose: Enable verbose output
        """
        self.board = board
        self.move_pattern = move_pattern or KnightMoves.STANDARD_MOVES
        self.allow_revisit = allow_revisit
        self.verbose = verbose
        self.solutions: List[List[Tuple[int, int]]] = []

    def find_all_solutions(self, max_solutions: Optional[int] = None) -> List[List[Tuple[int, int]]]:
        """
        Find all valid knight tour solutions.

        Args:
            max_solutions: Maximum number of solutions to find (None = all)

        Returns:
            List of solutions, each solution is a list of (row, col) tuples
        """
        model = cp_model.CpModel()

        # Get all cells
        cells = self.board.get_all_cells()
        num_cells = len(cells)
        start_cell = self.board.get_cell(0, 0)

        # Create position -> step index mapping
        # position_to_step[cell] = step number (0 to num_cells-1)
        position_to_step = {}
        for cell in cells:
            position_to_step[cell.to_tuple()] = model.NewIntVar(
                0, num_cells - 1, f"pos_({cell.row},{cell.col})"
            )

        # Create step -> position mapping
        # step_to_position[step] = cell index
        step_to_cell = [None] * num_cells
        cell_list = sorted(cells)

        for step in range(num_cells):
            step_to_cell[step] = model.NewIntVar(
                0, len(cell_list) - 1, f"step_{step}"
            )

        # Create precedence variables for consecutive moves
        # move_exists[i][j] = True if we move from cell i to cell j
        move_edges = {}
        for cell in cells:
            neighbors = self.board.get_neighbors(cell, self.move_pattern)
            for neighbor in neighbors:
                move_edges[(cell.to_tuple(), neighbor.to_tuple())] = model.NewBoolVar(
                    f"move_{cell.row},{cell.col}_{neighbor.row},{neighbor.col}"
                )

        # Constraint 1: Starting position is (0, 0)
        model.Add(position_to_step[(0, 0)] == 0)

        # Constraint 2: All position steps are different (Hamiltonian path constraint)
        # Only if we don't allow revisits
        if not self.allow_revisit:
            step_values = [position_to_step[cell.to_tuple()] for cell in cells]
            model.AddAllDifferent(step_values)

        # Constraint 3: Knight move constraints
        for cell in cells:
            neighbors = self.board.get_neighbors(cell, self.move_pattern)
            for neighbor in neighbors:
                key = (cell.to_tuple(), neighbor.to_tuple())
                # If move exists, then step difference must be 1
                # move_edges[key] => position_to_step[neighbor] == position_to_step[cell] + 1
                move_edges[key] = model.NewBoolVar(f"move_{cell.to_tuple()}_{neighbor.to_tuple()}")

        # Constraint 4: Connectivity - all cells reachable
        # For each cell, if it's visited at step i, it must move to a neighbor at step i+1
        for step in range(num_cells - 1):
            for cell in cells:
                # If this cell is visited at step i
                at_step_i = model.NewBoolVar(f"at_step_{step}_{cell.row},{cell.col}")
                model.Add(position_to_step[cell.to_tuple()] == step).OnlyEnforceIf(at_step_i)
                model.Add(position_to_step[cell.to_tuple()] != step).OnlyEnforceIf(at_step_i.Not())

                neighbors = self.board.get_neighbors(cell, self.move_pattern)
                if neighbors:
                    # At least one neighbor must be visited at step i+1
                    neighbor_at_next_step = []
                    for neighbor in neighbors:
                        b = model.NewBoolVar(f"next_{step}_{neighbor.row},{neighbor.col}")
                        model.Add(position_to_step[neighbor.to_tuple()] == step + 1).OnlyEnforceIf(b)
                        neighbor_at_next_step.append(b)

                    # If at step i, then must move to a neighbor at step i+1
                    if neighbor_at_next_step:
                        model.AddBoolOr(neighbor_at_next_step).OnlyEnforceIf(at_step_i)

        # Solve and collect solutions
        solver = cp_model.CpSolver()
        solution_callback = SolutionCollector(position_to_step, max_solutions or 1000)
        solver.Solve(model, solution_callback)

        if self.verbose:
            print(f"Status: {str(solution_callback.status).split(".")[-1]}")

        return solution_callback.solutions

    def check_reachability(self) -> bool:
        """Check if all cells can be reached from the starting position."""
        from collections import deque

        visited = set()
        queue = deque([(0, 0)])
        visited.add((0, 0))

        while queue:
            row, col = queue.popleft()
            cell = self.board.get_cell(row, col)
            neighbors = self.board.get_neighbors(cell, self.move_pattern)

            for neighbor in neighbors:
                pos = neighbor.to_tuple()
                if pos not in visited:
                    visited.add(pos)
                    queue.append(pos)

        return len(visited) == self.board.rows * self.board.cols


class SolutionCollector(cp_model.CpSolverSolutionCallback):
    """Collects all solutions from the solver."""

    def __init__(self, position_vars: dict, max_solutions: int):
        """
        Initialize the callback.

        Args:
            position_vars: Dictionary mapping (row, col) to position variables
            max_solutions: Maximum number of solutions to collect
        """
        cp_model.CpSolverSolutionCallback.__init__(self)
        self._position_vars = position_vars
        self._max_solutions = max_solutions
        self.solutions: List[List[Tuple[int, int]]] = []
        self.status = None

    def on_solution_callback(self):
        """Called when a solution is found."""
        if len(self.solutions) >= self._max_solutions:
            self.StopSearch()
            return

        # Reconstruct the path
        solution_path = [None] * len(self._position_vars)

        for pos, var in self._position_vars.items():
            step = self.Value(var)
            solution_path[step] = pos

        self.solutions.append(solution_path)

    def on_search_status_callback(self):
        """Called periodically during search."""
        self.status = self.StatusName()
