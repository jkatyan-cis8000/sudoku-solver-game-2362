# ARCHITECTURE.md

Written by team-lead before spawning teammates. This is the shared blueprint —
teammates read it to understand what they are building and how their module fits.
Update it when the structure changes; do not let it drift from the actual code.

## Module Structure

- src/board.py: 9x9 Sudoku board state, initial puzzle generation, cell validation
- src/game.py: Game flow, turn management, player input handling, win detection
- src/ui.py: Terminal-based UI rendering, user input parsing, display of board state
- src/main.py: Entry point, game initialization and loop

## Interfaces

- **board.py** exposes:
  - `Board` class with `__init__()` - creates empty 9x9 grid
  - `populate_puzzle(difficulty=1-5)` - fills grid with valid puzzle
  - `is_valid_move(row, col, value)` - checks if placing value is valid
  - `place_number(row, col, value)` - places number if valid
  - `is_complete()` - returns True if board is filled correctly
  - `display()` - returns string representation for UI

- **game.py** exposes:
  - `SudokuGame` class with `__init__(board=None)` - initializes game with board (creates new if None)
  - `make_move(row, col, value)` - processes player move
  - `is_game_over()` - checks win condition
  - `get_error_message()` - returns validation error if any
  - `reset()` - resets game to initial state
  - `get_board_state()` - returns current board state as dictionary

- **ui.py** exposes:
  - `TerminalUI` class with `__init__(game)` - binds to game instance
  - `render()` - draws current board state to terminal
  - `get_player_input()` - parses user input for moves
  - `show_message(msg)` - displays messages to player
  - `clear_screen()` - clears terminal for clean display

- **main.py** exposes:
  - `main()` - entry point that creates Board, Game, and UI instances
  - Runs the game loop until completion

## Shared Data Structures

- **Grid**: 9x9 list of lists, where each cell is either None (empty) or int 1-9
- **Move**: Tuple `(row: int, col: int, value: int)` representing a player move
- **BoardState**: Dictionary with keys:
  - `grid`: 9x9 grid
  - `initial_cells`: Set of `(row, col)` tuples that are pre-filled (immutable)

## External Dependencies

- No external dependencies required. Uses only Python standard library.
