import tkinter as tk
from database import Database
from ui import TicTacToeUI

def main():
    root = tk.Tk()
    db = Database()
    app = TicTacToeUI(root, db)
    root.mainloop()

if __name__ == "__main__":
    main()
