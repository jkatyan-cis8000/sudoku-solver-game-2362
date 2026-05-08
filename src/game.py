"""Sudoku game module managing flow, moves, and win detection."""

from board import Board


class SudokuGame:
    """Manages Sudoku game flow, player moves, and win detection."""

    def __init__(self, board=None):
        """Initialize game with a board.
        
        Args:
            board: Board instance. If None, creates a new board with difficulty 3.
        """
        self.board = board if board is not None else Board()
        self.board.populate_puzzle(difficulty=3)
        self.errors = []
        self.current_move = None

    def make_move(self, row, col, value):
        """Process a player move.
        
        Args:
            row: Row index (0-8)
            col: Column index (0-8)
            value: Value to place (1-9)
            
        Returns:
            Tuple of (success: bool, error_message: str or None)
        """
        if self.board.grid[row][col] is not None:
            return False, "Cell already filled"
        
        if not (1 <= value <= 9):
            return False, "Value must be between 1 and 9"
        
        if not self.board.is_valid_move(row, col, value):
            return False, self._get_error_message(row, col, value)
        
        self.board.place_number(row, col, value)
        return True, None

    def _get_error_message(self, row, col, value):
        """Generate descriptive error message for invalid move."""
        errors = []
        
        for c in range(9):
            if self.board.grid[row][c] == value:
                errors.append(f"Row {row + 1} already contains {value}")
                break
        
        for r in range(9):
            if self.board.grid[r][col] == value:
                errors.append(f"Column {col + 1} already contains {value}")
                break
        
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for r in range(box_row, box_row + 3):
            for c in range(box_col, box_col + 3):
                if self.board.grid[r][c] == value:
                    errors.append(f"3x3 box already contains {value}")
                    break
        
        return "; ".join(errors) if errors else "Invalid move"

    def is_game_over(self):
        """Check if the game is won.
        
        Returns:
            True if the board is complete and correct.
        """
        return self.board.is_complete()

    def get_error_message(self):
        """Return the last error message."""
        return self.errors[-1] if self.errors else None

    def reset(self):
        """Reset the game to initial state."""
        self.errors = []
        self.board = Board()
        self.board.populate_puzzle(difficulty=3)

    def get_board_state(self):
        """Return current board state as dictionary."""
        return {
            "grid": [row[:] for row in self.board.grid],
            "initial_cells": self.board.initial_cells.copy()
        }
