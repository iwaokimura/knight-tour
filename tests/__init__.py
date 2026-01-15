"""
Knight Tour Problem Solver
A Python program to solve the generalized knight tour problem using Google OR-Tools.
"""

from knight_tour.board import Board, Cell
from knight_tour.knight import KnightMoves
from knight_tour.solver import KnightTourSolver, SolutionCollector

__version__ = "0.1.0"
__all__ = [
    "Board",
    "Cell",
    "KnightMoves",
    "KnightTourSolver",
    "SolutionCollector",
]
