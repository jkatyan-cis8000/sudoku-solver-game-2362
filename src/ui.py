"""Terminal UI module for Sudoku game."""

import os
import sys


class TerminalUI:
    """Terminal-based UI for Sudoku game."""

    def __init__(self, game):
        """Initialize UI with game instance.
        
        Args:
            game: SudokuGame instance to interact with.
        """
        self.game = game

    def render(self):
        """Draw current board state to terminal."""
        self._clear_screen()
        print("=" * 31)
        print("       SUDOKU PUZZLE")
        print("=" * 31)
        print()
        print(self.game.board.display())
        print()
        if self.game.errors:
            print(f"ERROR: {self.game.errors[-1]}")
            print()

    def get_player_input(self):
        """Parse user input for moves.
        
        Returns:
            Tuple of (row, col, value) or None if invalid input.
        """
        try:
            user_input = input("Enter row (1-9), col (1-9), value (1-9) or 'q' to quit: ").strip()
            
            if user_input.lower() == 'q':
                return None
            
            parts = user_input.split()
            if len(parts) != 3:
                print("Invalid format. Use: row col value (e.g., '1 2 5')")
                return None
            
            row, col, value = map(int, parts)
            
            if not (1 <= row <= 9 and 1 <= col <= 9 and 1 <= value <= 9):
                print("All values must be between 1 and 9")
                return None
            
            return row - 1, col - 1, value
            
        except ValueError:
            print("Invalid input. Please enter numbers only.")
            return None
        except KeyboardInterrupt:
            return None

    def show_message(self, msg):
        """Display message to player."""
        print(msg)

    def clear_screen(self):
        """Clear terminal for clean display."""
        self._clear_screen()

    def _clear_screen(self):
        """Clear terminal screen."""
        os.system('cls' if os.name == 'nt' else 'clear')

    def show_win_message(self):
        """Display victory message."""
        print()
        print("=" * 31)
        print("   CONGRATULATIONS! YOU WON!")
        print("=" * 31)
        print()
        print(self.game.board.display())
        print()

    def show_error(self, error_msg):
        """Display error message."""
        print(f"ERROR: {error_msg}")
        input("Press Enter to continue...")
