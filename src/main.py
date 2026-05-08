"""Sudoku main module - entry point for the game."""

import sys
from board import Board
from game import SudokuGame
from ui import TerminalUI


def main():
    """Entry point for the Sudoku game."""
    print("Initializing Sudoku Game...")
    print()
    
    board = Board()
    game = SudokuGame(board)
    ui = TerminalUI(game)
    
    print("Puzzle generated! Fill in the empty cells.")
    print("Enter moves as: row col value (e.g., '1 2 5')")
    print()
    
    while not game.is_game_over():
        ui.render()
        
        move = ui.get_player_input()
        
        if move is None:
            print("\nThanks for playing!")
            return
        
        row, col, value = move
        
        success, error = game.make_move(row, col, value)
        
        if success:
            game.errors = []
        else:
            game.errors.append(error)
    
    ui.show_win_message()


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nGame interrupted. Goodbye!")
        sys.exit(0)
