import tkinter as tk
from tkinter import ttk

class BotonAnalisisView(ttk.Frame):
    def __init__(self, parent, controlador):
        super().__init__(parent)
        self.controlador = controlador

        # --- ESTILO PERSONALIZADO ---
        self.style = ttk.Style()
        
        # Definimos un estilo para el botón de "Alerta/Media"
        # Usamos un color naranja/rojizo para que destaque
        self.style.configure(
            "Analisis.TButton",
            font=("Arial", 10, "bold"),
            foreground="black",
            padding=10
        )

        # --- WIDGETS ---
        self.btn_analizar = ttk.Button(
            self,
            text="📊 ANALIZAR MEDIAS Y RIESGOS",
            command=self.controlador.ejecutar_analisis_completo,
            style="Analisis.TButton",
            width=30
        )
        self.btn_analizar.pack(side=tk.RIGHT, padx=20, pady=10)