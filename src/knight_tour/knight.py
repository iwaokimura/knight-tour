"""
Knight movement patterns.
"""

from typing import List, Tuple


class KnightMoves:
    """Predefined and custom knight movement patterns."""

    # Standard chess knight moves (L-shaped: 2 in one direction, 1 perpendicular)
    STANDARD_MOVES = [
        (2, 1), (2, -1),
        (-2, 1), (-2, -1),
        (1, 2), (1, -2),
        (-1, 2), (-1, -2),
    ]

    # Extended knight moves (can reach all cells on larger boards)
    EXTENDED_MOVES = [
        (2, 1), (2, -1),
        (-2, 1), (-2, -1),
        (1, 2), (1, -2),
        (-1, 2), (-1, -2),
        (3, 0), (0, 3),  # Additional moves for larger boards
        (-3, 0), (0, -3),
    ]

    # Wazir moves (one step orthogonal)
    WAZIR_MOVES = [
        (1, 0), (-1, 0), (0, 1), (0, -1)
    ]

    # Fairy chess: compound moves
    CAMEL_MOVES = [
        (3, 1), (3, -1),
        (-3, 1), (-3, -1),
        (1, 3), (1, -3),
        (-1, 3), (-1, -3),
    ]

    @staticmethod
    def validate_moves(moves: List[Tuple[int, int]]) -> bool:
        """Validate that moves are non-zero tuples."""
        return all(
            isinstance(m, tuple) and len(m) == 2 and (m[0] != 0 or m[1] != 0)
            for m in moves
        )

    @staticmethod
    def parse_moves_string(moves_str: str) -> List[Tuple[int, int]]:
        """
        Parse a string representation of moves.

        Format: "(dr1,dc1),(dr2,dc2),..."
        Example: "(2,1),(1,2),(2,-1),(1,-2),(-2,1),(-1,2),(-2,-1),(-1,-2)"

        Args:
            moves_str: String representation of moves

        Returns:
            List of (delta_row, delta_col) tuples

        Raises:
            ValueError: If format is invalid
        """
        try:
            moves = []
            # Remove whitespace and split by ),(
            moves_str = moves_str.replace(" ", "")
            parts = moves_str.split("),(")

            for part in parts:
                # Clean up parentheses
                part = part.strip("()")
                dr, dc = map(int, part.split(","))
                moves.append((dr, dc))

            if not KnightMoves.validate_moves(moves):
                raise ValueError("Invalid move tuples")

            return moves
        except (ValueError, IndexError) as e:
            raise ValueError(f"Invalid moves format: {moves_str}") from e
