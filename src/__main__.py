# src/__main__.py
import tkinter as tk
from controllers.app_controller import AppController

if __name__ == "__main__":
    root = tk.Tk()
    # Solo arrancamos el controlador y el loop
    AppController(root)
    root.mainloop()

