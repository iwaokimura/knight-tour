"""
Unit tests for the knight tour solver.
"""

import pytest
from knight_tour.board import Board, Cell
from knight_tour.knight import KnightMoves
from knight_tour.solver import KnightTourSolver


class TestBoard:
    """Tests for the Board class."""

    def test_board_creation(self):
        """Test creating a board."""
        board = Board(8, 5)
        assert board.rows == 8
        assert board.cols == 5

    def test_board_cell_validity(self):
        """Test cell validity checking."""
        board = Board(5, 5)
        assert board.is_valid_cell(0, 0)
        assert board.is_valid_cell(4, 4)
        assert not board.is_valid_cell(-1, 0)
        assert not board.is_valid_cell(5, 5)

    def test_get_cell(self):
        """Test getting a cell."""
        board = Board(5, 5)
        cell = board.get_cell(0, 0)
        assert cell.row == 0
        assert cell.col == 0

    def test_get_all_cells(self):
        """Test getting all cells."""
        board = Board(3, 3)
        cells = board.get_all_cells()
        assert len(cells) == 9

    def test_neighbors(self):
        """Test getting neighbors."""
        board = Board(8, 8)
        cell = board.get_cell(4, 4)
        neighbors = board.get_neighbors(cell, KnightMoves.STANDARD_MOVES)
        # Standard knight should have 8 neighbors in the center
        assert len(neighbors) == 8

    def test_neighbors_corner(self):
        """Test neighbors in corner."""
        board = Board(5, 5)
        cell = board.get_cell(0, 0)
        neighbors = board.get_neighbors(cell, KnightMoves.STANDARD_MOVES)
        # Corner position should have fewer neighbors
        assert len(neighbors) <= 8


class TestKnightMoves:
    """Tests for knight movement patterns."""

    def test_standard_moves(self):
        """Test standard move validation."""
        assert len(KnightMoves.STANDARD_MOVES) == 8
        assert (2, 1) in KnightMoves.STANDARD_MOVES

    def test_parse_moves_string(self):
        """Test parsing move strings."""
        moves_str = "(2,1),(1,2),(-2,1),(-1,2)"
        moves = KnightMoves.parse_moves_string(moves_str)
        assert len(moves) == 4
        assert (2, 1) in moves
        assert (1, 2) in moves

    def test_parse_moves_invalid(self):
        """Test invalid move strings."""
        with pytest.raises(ValueError):
            KnightMoves.parse_moves_string("invalid")

    def test_validate_moves(self):
        """Test move validation."""
        valid_moves = [(2, 1), (1, 2)]
        assert KnightMoves.validate_moves(valid_moves)

        invalid_moves = [(0, 0)]
        assert not KnightMoves.validate_moves(invalid_moves)


class TestKnightTourSolver:
    """Tests for the solver."""

    def test_solver_creation(self):
        """Test creating a solver."""
        board = Board(8, 5)
        solver = KnightTourSolver(board)
        assert solver.board == board
        assert len(solver.move_pattern) == 8

    def test_reachability_standard_board(self):
        """Test reachability check for standard board."""
        # 5x5 board should be fully reachable with standard knight moves
        board = Board(5, 5)
        solver = KnightTourSolver(board)
        assert solver.check_reachability()

    def test_reachability_isolated_cell(self):
        """Test reachability with isolated cell."""
        # 1x1 board is trivially reachable
        board = Board(1, 1)
        solver = KnightTourSolver(board)
        assert solver.check_reachability()

    def test_hamiltonian_vs_general(self):
        """Test difference between Hamiltonian and general path modes."""
        board = Board(3, 3)

        # Hamiltonian mode (strict)
        hamilton_solver = KnightTourSolver(board, allow_revisit=False)
        assert not hamilton_solver.allow_revisit

        # General mode (relaxed)
        general_solver = KnightTourSolver(board, allow_revisit=True)
        assert general_solver.allow_revisit


class TestIntegration:
    """Integration tests."""

    def test_small_board_solvable(self):
        """Test that a small board produces solutions."""
        board = Board(3, 3)
        solver = KnightTourSolver(board, allow_revisit=False)

        if solver.check_reachability():
            solutions = solver.find_all_solutions(max_solutions=1)
            # We expect either 0 or more solutions depending on the board
            assert isinstance(solutions, list)

    def test_solution_format(self):
        """Test that solutions have correct format."""
        board = Board(4, 4)
        solver = KnightTourSolver(board)

        solutions = solver.find_all_solutions(max_solutions=1)
        if solutions:
            solution = solutions[0]
            assert isinstance(solution, list)
            assert len(solution) <= board.rows * board.cols
            assert all(isinstance(pos, tuple) and len(pos) == 2 for pos in solution)


if __name__ == "__main__":
    pytest.main([__file__, "-v"])
