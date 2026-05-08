"""Sudoku board module with puzzle generation and validation."""

import random


class Board:
    """9x9 Sudoku board with puzzle generation and validation."""

    def __init__(self):
        """Create an empty 9x9 grid."""
        self.grid = [[None for _ in range(9)] for _ in range(9)]
        self.initial_cells = set()

    def populate_puzzle(self, difficulty=3):
        """Generate a valid Sudoku puzzle using backtracking.
        
        Args:
            difficulty: 1-5, where 1 is easiest (fewest empty cells) and 5 is hardest.
        """
        self.grid = [[None for _ in range(9)] for _ in range(9)]
        self.initial_cells = set()
        
        self._fill_diagonal()
        self._solve_backtracking()
        
        cells_to_remove = {1: 30, 2: 40, 3: 50, 4: 60, 5: 70}
        remove_count = cells_to_remove.get(difficulty, 50)
        
        cells = [(r, c) for r in range(9) for c in range(9)]
        random.shuffle(cells)
        
        for r, c in cells[:remove_count]:
            self.grid[r][c] = None
        
        for r in range(9):
            for c in range(9):
                if self.grid[r][c] is not None:
                    self.initial_cells.add((r, c))

    def _fill_diagonal(self):
        """Fill the 3x3 diagonal boxes with valid numbers."""
        for i in range(0, 9, 3):
            self._fill_box(i, i)

    def _fill_box(self, row, col):
        """Fill a 3x3 box with numbers 1-9 in random order."""
        numbers = list(range(1, 10))
        random.shuffle(numbers)
        
        for i in range(3):
            for j in range(3):
                self.grid[row + i][col + j] = numbers[i * 3 + j]

    def _solve_backtracking(self):
        """Solve the board using backtracking algorithm."""
        for row in range(9):
            for col in range(9):
                if self.grid[row][col] is None:
                    for num in range(1, 10):
                        if self.is_valid_move(row, col, num):
                            self.grid[row][col] = num
                            if self._solve_backtracking():
                                return True
                            self.grid[row][col] = None
                    return False
        return True

    def is_valid_move(self, row, col, value):
        """Check if placing value at (row, col) is valid.
        
        Args:
            row: Row index (0-8)
            col: Column index (0-8)
            value: Value to check (1-9)
            
        Returns:
            True if the move is valid according to Sudoku rules.
        """
        if not (1 <= value <= 9):
            return False
        
        if self.grid[row][col] is not None:
            return False
        
        for c in range(9):
            if self.grid[row][c] == value:
                return False
        
        for r in range(9):
            if self.grid[r][col] == value:
                return False
        
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for r in range(box_row, box_row + 3):
            for c in range(box_col, box_col + 3):
                if self.grid[r][c] == value:
                    return False
        
        return True

    def place_number(self, row, col, value):
        """Place a number on the board if valid.
        
        Args:
            row: Row index (0-8)
            col: Column index (0-8)
            value: Value to place (1-9)
            
        Returns:
            True if placement succeeded, False otherwise.
        """
        if not self.is_valid_move(row, col, value):
            return False
        
        self.grid[row][col] = value
        return True

    def is_complete(self):
        """Check if the board is completely filled and correct.
        
        Returns:
            True if board is filled correctly according to Sudoku rules.
        """
        for row in range(9):
            for col in range(9):
                if self.grid[row][col] is None:
                    return False
        
        for row in range(9):
            for col in range(9):
                value = self.grid[row][col]
                self.grid[row][col] = None
                if not self.is_valid_move(row, col, value):
                    self.grid[row][col] = value
                    return False
                self.grid[row][col] = value
        
        return True

    def display(self):
        """Return a string representation of the board for display."""
        lines = []
        lines.append("+" + "-" * 7 + "+" + "-" * 7 + "+" + "-" * 7 + "+")
        
        for row in range(9):
            line = "|"
            for col in range(9):
                value = self.grid[row][col]
                line += f" {value if value is not None else ' '} "
                if (col + 1) % 3 == 0:
                    line += "|"
            lines.append(line)
            
            if (row + 1) % 3 == 0:
                lines.append("+" + "-" * 7 + "+" + "-" * 7 + "+" + "-" * 7 + "+")
        
        return "\n".join(lines)
