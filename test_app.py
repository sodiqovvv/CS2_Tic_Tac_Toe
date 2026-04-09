import os
import sqlite3
from database import Database
from game_logic import TicTacToeGame, MatchManager

def test_database():
    db_name = "test_tictactoe.db"
    if os.path.exists(db_name):
        os.remove(db_name)

    db = Database(db_name)
    db.save_game("X", "10s", "2-1")

    analytics = db.get_analytics()
    assert analytics['total_games'] == 1
    assert analytics['highest_score'] == 2
    assert analytics['lowest_score'] == 2

    db.save_game("O", "15s", "3-0")
    analytics = db.get_analytics()
    assert analytics['total_games'] == 2
    assert analytics['highest_score'] == 3
    assert analytics['lowest_score'] == 2

    os.remove(db_name)
    print("Database tests passed!")

def test_match_manager_best_of_5():
    mm = MatchManager("User vs User", 5)
    # Rounds to win: 3
    mm.record_round_result("X")
    mm.record_round_result("X")
    assert mm.winner is None
    mm.record_round_result("X")
    assert mm.winner == "X"
    assert mm.get_score_string() == "3-0"
    print("Match Manager Best of 5 tests passed!")

def test_match_manager_ties():
    mm = MatchManager("User vs User", 3)
    mm.record_round_result(None) # Tie
    mm.record_round_result("X")
    mm.record_round_result(None) # Tie
    # History: [Tie, X, Tie]. X wins 1-0
    assert mm.winner == "X"
    assert mm.get_score_string() == "1-0"
    print("Match Manager ties tests passed!")

if __name__ == "__main__":
    test_database()
    test_match_manager_best_of_5()
    test_match_manager_ties()
