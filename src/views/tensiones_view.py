import tkinter as tk
from tkinter import ttk

class VistaTensiones(ttk.LabelFrame):
    def __init__(self, parent, coleccion):
        super().__init__(parent, text=" Historial de Tensiones ", padding=10)
        self.coleccion = coleccion

        columnas = ("Fecha", "Sistolica", "Diastolica")
        self.tabla = ttk.Treeview(self, columns=columnas, show="headings")
        for col in columnas: self.tabla.heading(col, text=col)
        self.tabla.pack(fill=tk.BOTH, expand=True)

        self.lbl_media = ttk.Label(
            self, 
            text="Seleccione un paciente para calcular media", 
            font=("Arial", 10, "bold"),
            foreground="darkblue",
            padding=(0, 10, 0, 0) # Espaciado superior para que no pegue a la tabla
        )
        self.lbl_media.pack(side=tk.BOTTOM, fill=tk.X)

    def limpiar_y_cargar(self, id_paciente):
        for i in self.tabla.get_children(): self.tabla.delete(i)
        
        for t in self.coleccion.find({"id_paciente": id_paciente}):
            v = t.get("valores", {})
            self.tabla.insert("", tk.END, values=(t.get("fecha"), v.get("sistolica"), v.get("diastolica")))
    
    def actualizar_texto_media(self, mensaje):
        """
        El controlador llamará a este método pasándole 
        el string ya cocinado.
        """
        self.lbl_media.config(text=mensaje)

    