import tkinter as tk
from gui import BudgetManagerGUI

def main():
    root = tk.Tk()
    app = BudgetManagerGUI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
