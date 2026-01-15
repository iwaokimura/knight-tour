"""
Command-line interface for the knight tour solver.
"""

import argparse
import sys
from typing import Optional, List, Tuple
from .board import Board
from .knight import KnightMoves
from .solver import KnightTourSolver


def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Solve the generalized knight tour problem using OR-Tools",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Basic 8x5 board with standard knight moves
  uv run knight-tour --rows 8 --cols 5

  # Allow cells to be visited multiple times
  uv run knight-tour --rows 8 --cols 5 --allow-revisit

  # Custom movement pattern
  uv run knight-tour --rows 8 --cols 5 --moves "(2,1),(1,2),(2,-1),(1,-2),(-2,1),(-1,2),(-2,-1),(-1,-2)"

  # Custom board with verbose output
  uv run knight-tour --rows 5 --cols 5 --verbose --max-solutions 10
        """,
    )

    parser.add_argument(
        "--rows",
        type=int,
        default=8,
        help="Number of rows on the board (default: 8)",
    )

    parser.add_argument(
        "--cols",
        type=int,
        default=5,
        help="Number of columns on the board (default: 5)",
    )

    parser.add_argument(
        "--allow-revisit",
        action="store_true",
        help="Allow cells to be visited multiple times (general path mode)",
    )

    parser.add_argument(
        "--moves",
        type=str,
        default=None,
        help=(
            'Custom movement pattern as string: "(dr1,dc1),(dr2,dc2),..." '
            'Default uses standard 8-direction knight moves'
        ),
    )

    parser.add_argument(
        "--moves-preset",
        type=str,
        default="standard",
        choices=["standard", "extended", "wazir", "camel"],
        help="Use a predefined movement pattern",
    )

    parser.add_argument(
        "--verbose",
        action="store_true",
        help="Enable verbose output",
    )

    parser.add_argument(
        "--max-solutions",
        type=int,
        default=None,
        help="Maximum number of solutions to find",
    )

    parser.add_argument(
        "--no-visualization",
        action="store_true",
        help="Do not visualize solutions",
    )

    return parser.parse_args()


def get_move_pattern(args: argparse.Namespace) -> List[Tuple[int, int]]:
    """Get the movement pattern from arguments."""
    if args.moves:
        try:
            return KnightMoves.parse_moves_string(args.moves)
        except ValueError as e:
            print(f"Error parsing custom moves: {e}", file=sys.stderr)
            sys.exit(1)

    # Use preset moves
    preset_map = {
        "standard": KnightMoves.STANDARD_MOVES,
        "extended": KnightMoves.EXTENDED_MOVES,
        "wazir": KnightMoves.WAZIR_MOVES,
        "camel": KnightMoves.CAMEL_MOVES,
    }

    return preset_map[args.moves_preset]


def print_header(args: argparse.Namespace, move_pattern: List[Tuple[int, int]]):
    """Print the problem configuration."""
    print("=" * 70)
    print("Knight Tour Problem Solver")
    print("=" * 70)
    print(f"Board Size:        {args.rows} rows × {args.cols} columns")
    print(f"Start Position:    (0, 0)")
    print(f"Mode:              {'General Path (cells can be revisited)' if args.allow_revisit else 'Hamiltonian Path (each cell visited once)'}")
    print(f"Movement Pattern:  {args.moves_preset if not args.moves else 'Custom'}")
    print(f"Moves:             {move_pattern}")
    print(f"Total Cells:       {args.rows * args.cols}")
    print("=" * 70)
    print()


def format_solution(solution: List[Tuple[int, int]], board: Board) -> str:
    """Format a solution for display."""
    return board.visualize(solution)


def main():
    """Main entry point."""
    args = parse_arguments()

    # Validate arguments
    if args.rows < 1 or args.cols < 1:
        print("Error: Board dimensions must be positive", file=sys.stderr)
        sys.exit(1)

    if args.max_solutions is not None and args.max_solutions < 1:
        print("Error: max-solutions must be positive", file=sys.stderr)
        sys.exit(1)

    # Create board and get move pattern
    board = Board(args.rows, args.cols)
    move_pattern = get_move_pattern(args)

    # Print header
    print_header(args, move_pattern)

    # Create solver
    solver = KnightTourSolver(
        board=board,
        move_pattern=move_pattern,
        allow_revisit=args.allow_revisit,
        verbose=args.verbose,
    )

    # Check if problem is feasible
    if not solver.check_reachability():
        print("ERROR: Not all cells can be reached from the starting position (0, 0)")
        print("Please check your board size and movement pattern.")
        sys.exit(1)

    print("Searching for solutions...")
    print()

    # Find solutions
    import time
    start_time = time.time()
    solutions = solver.find_all_solutions(max_solutions=args.max_solutions)
    elapsed_time = time.time() - start_time

    # Report results
    print(f"Found {len(solutions)} solution(s) in {elapsed_time:.2f} seconds")
    print()

    # Display solutions
    if solutions and not args.no_visualization:
        display_limit = 3  # Display first 3 solutions
        for i, solution in enumerate(solutions[:display_limit], 1):
            print(f"Solution {i}:")
            print(format_solution(solution, board))
            print()

        if len(solutions) > display_limit:
            print(f"... and {len(solutions) - display_limit} more solutions")
            print()

    if args.verbose and solutions:
        print("First solution path:", solutions[0])
        print()

    print("=" * 70)


if __name__ == "__main__":
    main()
