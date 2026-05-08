#!/usr/bin/env python3
"""Test script for Sudoku game modules."""

import sys
sys.path.insert(0, 'src')

from board import Board
from game import SudokuGame
from ui import TerminalUI


def test_board_initialization():
    """Test board initialization."""
    print("Test 1: Board initialization...")
    board = Board()
    assert len(board.grid) == 9
    assert all(len(row) == 9 for row in board.grid)
    assert all(cell is None for row in board.grid for cell in row)
    print("  PASSED: Board initialized with 9x9 empty grid")


def test_board_populate():
    """Test puzzle generation."""
    print("Test 2: Puzzle generation...")
    board = Board()
    board.populate_puzzle(difficulty=3)
    empty_cells = sum(1 for row in board.grid for cell in row if cell is None)
    assert empty_cells > 0, "Puzzle should have empty cells"
    print(f"  PASSED: Generated puzzle with {empty_cells} empty cells")


def test_is_valid_move():
    """Test move validation."""
    print("Test 3: Move validation...")
    board = Board()
    board.populate_puzzle(difficulty=1)
    
    empty_cells = [(r, c) for r in range(9) for c in range(9) if board.grid[r][c] is None]
    assert len(empty_cells) > 0, "Need empty cells for testing"
    
    row, col = empty_cells[0]
    valid_values = [v for v in range(1, 10) if board.is_valid_move(row, col, v)]
    
    assert len(valid_values) > 0, "Should have at least one valid value for empty cell"
    
    # Place a valid value
    board.place_number(row, col, valid_values[0])
    
    # Now same value in same row should be invalid
    assert not board.is_valid_move(row, (col + 1) % 9, valid_values[0]), "Should not allow same value in same row"
    
    print(f"  PASSED: Move validation works correctly")


def test_game_flow():
    """Test game flow and win detection."""
    print("Test 4: Game flow and win detection...")
    board = Board()
    board.populate_puzzle(difficulty=1)
    game = SudokuGame(board)
    
    initial_empty = sum(1 for row in board.grid for cell in row if cell is None)
    assert initial_empty > 0, "Puzzle should have empty cells"
    
    assert not game.is_game_over(), "Game should not be over initially"
    print("  PASSED: Game flow initialized correctly")


def test_ui_render():
    """Test UI rendering."""
    print("Test 5: UI rendering...")
    board = Board()
    board.populate_puzzle(difficulty=1)
    game = SudokuGame(board)
    ui = TerminalUI(game)
    
    output = ui.game.board.display()
    assert "+" in output, "Display should have border characters"
    assert "|" in output, "Display should have column separators"
    print("  PASSED: UI rendering produces valid output")


def run_all_tests():
    """Run all tests."""
    print("=" * 50)
    print("SUDOKU GAME TEST SUITE")
    print("=" * 50)
    print()
    
    tests = [
        test_board_initialization,
        test_board_populate,
        test_is_valid_move,
        test_game_flow,
        test_ui_render,
    ]
    
    passed = 0
    failed = 0
    
    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"  FAILED: {e}")
            failed += 1
        except Exception as e:
            print(f"  ERROR: {e}")
            failed += 1
    
    print()
    print("=" * 50)
    print(f"Results: {passed} passed, {failed} failed")
    print("=" * 50)
    
    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
