# src/__main__.py
import tkinter as tk
from views.main_window import MainWindow

def main():
    root = tk.Tk()
    root.title("Sistema de Gestión de Hipertensión")
    
    # Solo llamamos a la vista principal
    app = MainWindow(root)
    app.pack(fill="both", expand=True)
    root.mainloop()

if __name__ == "__main__":
    main()

