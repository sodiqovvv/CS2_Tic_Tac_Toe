import sqlite3

class Database:
    def __init__(self, db_name="tictactoe.db"):
        self.db_name = db_name
        self.initialize_db()

    def initialize_db(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS game_history (
                Game_no INTEGER PRIMARY KEY AUTOINCREMENT,
                Winner TEXT,
                Total_Time TEXT,
                Score TEXT
            )
        ''')
        conn.commit()
        conn.close()

    def save_game(self, winner, total_time, score):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO game_history (Winner, Total_Time, Score)
            VALUES (?, ?, ?)
        ''', (winner, total_time, score))
        conn.commit()
        conn.close()

    def get_analytics(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()

        cursor.execute('SELECT COUNT(*) FROM game_history')
        total_games = cursor.fetchone()[0]

        cursor.execute('SELECT Score FROM game_history')
        scores = cursor.fetchall()

        conn.close()

        if not scores:
            return {
                "total_games": 0,
                "highest_score": "N/A",
                "lowest_score": "N/A"
            }

        # Parse scores to find highest and lowest.
        # Score format is expected to be "X-Y" where X is winner's rounds, Y is loser's rounds.
        # "Highest score" could be interpreted as most rounds won by the winner.

        parsed_scores = []
        for s in scores:
            try:
                # Assuming score is like "3-0"
                winner_rounds = int(s[0].split('-')[0])
                parsed_scores.append(winner_rounds)
            except (ValueError, IndexError):
                continue

        if not parsed_scores:
            return {
                "total_games": total_games,
                "highest_score": "N/A",
                "lowest_score": "N/A"
            }

        return {
            "total_games": total_games,
            "highest_score": max(parsed_scores),
            "lowest_score": min(parsed_scores)
        }

    def get_all_history(self):
        conn = sqlite3.connect(self.db_name)
        cursor = conn.cursor()
        cursor.execute('SELECT * FROM game_history')
        history = cursor.fetchall()
        conn.close()
        return history
