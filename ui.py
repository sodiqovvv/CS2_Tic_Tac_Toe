import tkinter as tk
from tkinter import messagebox, ttk
import time
import random
from game_logic import TicTacToeGame, MatchManager, minimax

class TicTacToeUI:
    def __init__(self, root, db):
        self.root = root
        self.root.title("Tic-Tac-Toe Assignment 10")
        self.db = db

        self.match_manager = None
        self.start_time = 0
        self.turn_start_time = 0
        self.turn_timer_id = None
        self.total_timer_id = None
        self.spent_time = 0

        self.setup_main_menu()

    def setup_main_menu(self):
        self.clear_window()

        tk.Label(self.root, text="Tic-Tac-Toe", font=('Arial', 24)).pack(pady=20)

        tk.Label(self.root, text="Select Mode:").pack()
        self.mode_var = tk.StringVar(value="User vs AI")
        modes = ["User vs AI", "User vs User", "AI vs AI"]
        self.mode_menu = ttk.Combobox(self.root, textvariable=self.mode_var, values=modes, state="readonly")
        self.mode_menu.pack(pady=5)

        tk.Label(self.root, text="Match Type:").pack()
        self.match_type_var = tk.IntVar(value=3)
        tk.Radiobutton(self.root, text="Best of 3", variable=self.match_type_var, value=3).pack()
        tk.Radiobutton(self.root, text="Best of 5", variable=self.match_type_var, value=5).pack()

        tk.Button(self.root, text="Start Game", command=self.start_match).pack(pady=10)
        tk.Button(self.root, text="View Analytics", command=self.show_analytics).pack(pady=5)

    def clear_window(self):
        for widget in self.root.winfo_children():
            widget.destroy()

    def start_match(self):
        mode = self.mode_var.get()
        best_of = self.match_type_var.get()
        self.match_manager = MatchManager(mode, best_of)
        self.spent_time = 0
        self.start_time = time.time()
        self.setup_game_board()
        self.start_total_timer()
        self.next_round()

    def setup_game_board(self):
        self.clear_window()

        self.info_frame = tk.Frame(self.root)
        self.info_frame.pack(pady=10)

        self.round_label = tk.Label(self.info_frame, text=f"Round: {self.match_manager.current_round}", font=('Arial', 14))
        self.round_label.pack(side=tk.LEFT, padx=10)

        self.score_label = tk.Label(self.info_frame, text=f"Score: X: {self.match_manager.scores['X']} - O: {self.match_manager.scores['O']}", font=('Arial', 14))
        self.score_label.pack(side=tk.LEFT, padx=10)

        self.timer_label = tk.Label(self.root, text="Turn Timer: 5s", font=('Arial', 12), fg="red")
        self.timer_label.pack()

        self.total_time_label = tk.Label(self.root, text="Total Time: 0s", font=('Arial', 12))
        self.total_time_label.pack()

        self.board_frame = tk.Frame(self.root)
        self.board_frame.pack(pady=10)

        self.buttons = []
        for i in range(9):
            btn = tk.Button(self.board_frame, text=" ", font=('Arial', 20), width=5, height=2,
                            command=lambda i=i: self.on_click(i))
            btn.grid(row=i//3, column=i%3)
            self.buttons.append(btn)

        self.status_label = tk.Label(self.root, text="X's turn", font=('Arial', 12))
        self.status_label.pack(pady=10)

    def start_total_timer(self):
        self.spent_time = int(time.time() - self.start_time)
        self.total_time_label.config(text=f"Total Time: {self.spent_time}s")
        self.total_timer_id = self.root.after(1000, self.start_total_timer)

    def start_turn_timer(self):
        if self.turn_timer_id:
            self.root.after_cancel(self.turn_timer_id)
        self.remaining_turn_time = 5
        self.update_turn_timer()

    def update_turn_timer(self):
        self.timer_label.config(text=f"Turn Timer: {self.remaining_turn_time}s")
        if self.remaining_turn_time <= 0:
            self.handle_turn_timeout()
        else:
            self.remaining_turn_time -= 1
            self.turn_timer_id = self.root.after(1000, self.update_turn_timer)

    def handle_turn_timeout(self):
        current_player = self.current_player
        winner = 'O' if current_player == 'X' else 'X'
        messagebox.showinfo("Timeout", f"{current_player} took too long! {winner} wins this round.")
        self.end_round(winner)

    def next_round(self):
        self.match_manager.reset_round()
        self.current_player = 'X'
        self.update_board_ui()
        self.round_label.config(text=f"Round: {self.match_manager.current_round}")
        self.score_label.config(text=f"Score: X: {self.match_manager.scores['X']} - O: {self.match_manager.scores['O']}")

        if self.match_manager.mode == "AI vs AI":
            self.root.after(500, self.ai_move)
        else:
            self.start_turn_timer()

    def on_click(self, i):
        if self.match_manager.mode == "AI vs AI":
            return

        if self.match_manager.mode == "User vs AI" and self.current_player == 'O':
            return

        if self.match_manager.game.make_move(i, self.current_player):
            self.after_move()

    def after_move(self):
        if self.turn_timer_id:
            self.root.after_cancel(self.turn_timer_id)

        self.update_board_ui()

        if self.match_manager.game.current_winner:
            self.end_round(self.match_manager.game.current_winner)
            return

        if not self.match_manager.game.empty_squares():
            self.end_round(None)
            return

        self.current_player = 'O' if self.current_player == 'X' else 'X'
        self.status_label.config(text=f"{self.current_player}'s turn")

        if self.match_manager.mode == "User vs AI" and self.current_player == 'O':
            self.root.after(500, self.ai_move)
        elif self.match_manager.mode == "AI vs AI":
            self.root.after(500, self.ai_move)
        else:
            self.start_turn_timer()

    def ai_move(self):
        state = self.match_manager.game
        if state.num_empty_squares() == 9:
            move = random.choice(range(9))
        else:
            move = minimax(state, self.current_player, self.current_player)['position']

        if move is not None:
            self.match_manager.game.make_move(move, self.current_player)
            self.after_move()

    def update_board_ui(self):
        for i, val in enumerate(self.match_manager.game.board):
            self.buttons[i].config(text=val)

    def end_round(self, winner):
        if self.turn_timer_id:
            self.root.after_cancel(self.turn_timer_id)

        match_winner = self.match_manager.record_round_result(winner)

        if match_winner:
            self.end_match(match_winner)
        else:
            self.next_round()

    def end_match(self, winner):
        if self.total_timer_id:
            self.root.after_cancel(self.total_timer_id)

        final_score = self.match_manager.get_score_string()
        total_time_str = f"{self.spent_time}s"

        # Save to DB
        self.db.save_game(winner, total_time_str, final_score)

        self.show_post_game_results(winner, final_score, total_time_str)

    def show_post_game_results(self, winner, score, total_time):
        self.clear_window()
        tk.Label(self.root, text="Match Results", font=('Arial', 24)).pack(pady=20)

        if winner == 'Tie':
            tk.Label(self.root, text="It's a Tie Match!", font=('Arial', 18)).pack()
        else:
            tk.Label(self.root, text=f"Winner: {winner}", font=('Arial', 18)).pack()
            loser = 'O' if winner == 'X' else 'X'
            tk.Label(self.root, text=f"Loser: {loser}", font=('Arial', 14)).pack()

        tk.Label(self.root, text=f"Final Score: {score}", font=('Arial', 14)).pack()
        tk.Label(self.root, text=f"Total Rounds: {len(self.match_manager.history)}", font=('Arial', 14)).pack()
        tk.Label(self.root, text=f"Tie Rounds: {self.match_manager.ties}", font=('Arial', 14)).pack()
        tk.Label(self.root, text=f"Total Time: {total_time}", font=('Arial', 14)).pack()

        tk.Button(self.root, text="Main Menu", command=self.setup_main_menu).pack(pady=20)

    def show_analytics(self):
        self.clear_window()
        stats = self.db.get_analytics()

        tk.Label(self.root, text="Analytics Dashboard", font=('Arial', 24)).pack(pady=20)
        tk.Label(self.root, text=f"Total Games Played: {stats['total_games']}", font=('Arial', 14)).pack()
        tk.Label(self.root, text=f"Highest Score (Winner Rounds): {stats['highest_score']}", font=('Arial', 14)).pack()
        tk.Label(self.root, text=f"Lowest Score (Winner Rounds): {stats['lowest_score']}", font=('Arial', 14)).pack()

        # History table
        frame = tk.Frame(self.root)
        frame.pack(pady=10)

        columns = ("Game No", "Winner", "Total Time", "Score")
        tree = ttk.Treeview(frame, columns=columns, show="headings")
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=100)

        history = self.db.get_all_history()
        for row in history:
            tree.insert("", tk.END, values=row)

        tree.pack()

        tk.Button(self.root, text="Back to Menu", command=self.setup_main_menu).pack(pady=10)
