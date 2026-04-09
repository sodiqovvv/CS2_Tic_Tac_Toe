# Tic-Tac-Toe Game (Assignment 10)

This is a professional, modular Tic-Tac-Toe game built with Python and Tkinter.

## Features
- **Three Game Modes**: User vs AI, User vs User, and AI vs AI (Spectator).
- **Match Management**: Play 'Best of 3' or 'Best of 5' rounds.
- **Timers**:
    - Total match timer.
    - 5-second turn timer. If a move isn't made in time, the player loses the round.
- **Minimax AI**: A smart AI that makes optimal moves.
- **Database & Analytics**:
    - All game results are stored in a local SQLite database.
    - Analytics dashboard showing total games and high/low scores.
- **Clean UI**: Built using Tkinter and ttk.

## Project Structure
- `main.py`: The entry point of the application.
- `ui.py`: Contains the Tkinter user interface components and timer logic.
- `game_logic.py`: Implements Tic-Tac-Toe rules, Minimax AI, and match management.
- `database.py`: Handles SQLite database operations for game history and analytics.

## Setup Instructions

### Prerequisites
- Python 3.x installed.
- Tkinter library (usually comes with Python).

### Installation & Execution
1. **Clone the repository**:
   ```bash
   git clone <repository-url>
   cd <repository-directory>
   ```

2. **Run the game**:
   ```bash
   python3 main.py
   ```

3. **Playing the game**:
   - Select the desired mode and match type (Best of 3 or 5) from the main menu.
   - Click "Start Game".
   - Make moves by clicking on the board squares (for User modes).
   - View your game history and stats by clicking "View Analytics" on the main menu.

## Testing
To run the logic and integration tests, use:
```bash
python3 test_logic.py
python3 test_app.py
```
