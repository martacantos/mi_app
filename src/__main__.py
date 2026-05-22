# src/__main__.py
import tkinter as tk
from views.main_window import MainWindow
import sys
import os
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
def main():
    root = tk.Tk()

    app = MainWindow(root)
    
    root.mainloop()

if __name__ == "__main__":
    main()