import tkinter as tk
from tkinter import ttk

class VistaTensiones(ttk.Frame): 
    def __init__(self, parent, controlador):
        # Heredamos usando el estilo clínico plano
        super().__init__(parent, style="FondoClinico.TFrame")
        self.controlador = controlador

        # Título limpio, plano y moderno
        self.lbl_titulo = tk.Label(
            self, 
            text="📊 HISTORIAL DE TENSIONES", 
            font=("Arial", 10, "bold"), 
            bg="#abd5fe", 
            fg="#1e3a8a"  
        )
        self.lbl_titulo.pack(anchor="w", pady=(0, 8))

        # Contenedor interno para organizar la tabla y sus componentes derivados
        marco_interno = ttk.Frame(self, style="FondoClinico.TFrame")
        marco_interno.pack(fill=tk.BOTH, expand=True, padx=(5, 0)) # Margen izquierdo para separar en azul

        columnas = ("Fecha", "Sistolica", "Diastolica")
        self.tabla = ttk.Treeview(marco_interno, columns=columnas, show="headings")
        
        self.tabla.heading("Fecha", text="Fecha")
        self.tabla.heading("Sistolica", text="SYS (Sistólica)")
        self.tabla.heading("Diastolica", text="DIA (Diastólica)")
        
        self.tabla.column("Fecha", width=120, anchor="center")
        self.tabla.column("Sistolica", width=100, anchor="center")
        self.tabla.column("Diastolica", width=100, anchor="center")
        
        scrollbar = ttk.Scrollbar(marco_interno, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        
        self.tabla.pack(side="left", fill=tk.BOTH, expand=True)
        scrollbar.pack(side="right", fill="y")

        self.lbl_media = tk.Label(
            marco_interno, # <-- Cambiado de 'self' a 'marco_interno'
            text="Seleccione un paciente para calcular media", 
            font=("Arial", 10, "bold"),
            bg="#abd5fe",        
            fg="#1e3a8a",        
            anchor="w",
            pady=10              
        )
        # Al estar en el contenedor interno, fill=tk.X solo llenará el ancho de su propia columna
        self.lbl_media.pack(side=tk.BOTTOM, fill=tk.X, before=self.tabla) 

    def limpiar_y_cargar(self, id_paciente):
        """Limpia la tabla y carga las tensiones del paciente seleccionado"""
        for i in self.tabla.get_children(): 
            self.tabla.delete(i)
        
        tensiones = self.controlador.repo_tensiones.obtener_por_paciente(id_paciente)
        
        for t in tensiones:
            self.tabla.insert("", tk.END, values=(t.fecha, t.sistolica, t.diastolica))

    def actualizar_texto_media(self, mensaje):
        """El controlador llamará a este método pasándole el string."""
        self.lbl_media.config(text=mensaje)


class VistaTensiones(ttk.Frame): 
    def __init__(self, parent, controlador):
        # Heredamos usando el estilo clínico plano
        super().__init__(parent, style="FondoClinico.TFrame")
        self.controlador = controlador

        # Título limpio, plano y moderno
        self.lbl_titulo = tk.Label(
            self, 
            text="📊 HISTORIAL DE TENSIONES", 
            font=("Arial", 10, "bold"), 
            bg="#abd5fe", 
            fg="#1e3a8a"  
        )
        self.lbl_titulo.pack(anchor="w", pady=(0, 8))

        # Contenedor interno para organizar la tabla y sus componentes derivados
        marco_interno = ttk.Frame(self, style="FondoClinico.TFrame")
        marco_interno.pack(fill=tk.BOTH, expand=True, padx=(5, 0)) # Margen izquierdo para separar en azul

        columnas = ("Fecha", "Sistolica", "Diastolica")
        self.tabla = ttk.Treeview(marco_interno, columns=columnas, show="headings")
        
        self.tabla.heading("Fecha", text="Fecha")
        self.tabla.heading("Sistolica", text="SYS (Sistólica)")
        self.tabla.heading("Diastolica", text="DIA (Diastólica)")
        
        self.tabla.column("Fecha", width=120, anchor="center")
        self.tabla.column("Sistolica", width=100, anchor="center")
        self.tabla.column("Diastolica", width=100, anchor="center")
        
        scrollbar = ttk.Scrollbar(marco_interno, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        
        self.tabla.pack(side="left", fill=tk.BOTH, expand=True)
        scrollbar.pack(side="right", fill="y")

        # ─── SOLUCIÓN AL PACK EN ANCHO ENTERO ───
        # En lugar de empaquetarlo en la raíz 'self' (que rompe las dimensiones de la pantalla),
        # lo empaquetamos abajo del marco_interno. Así respeta el ancho exacto de su tabla.
        self.lbl_media = tk.Label(
            marco_interno, # <-- Cambiado de 'self' a 'marco_interno'
            text="Seleccione un paciente para calcular media", 
            font=("Arial", 10, "bold"),
            bg="#abd5fe",        
            fg="#1e3a8a",        
            anchor="w",
            pady=10              
        )
        # Al estar en el contenedor interno, fill=tk.X solo llenará el ancho de su propia columna
        self.lbl_media.pack(side=tk.BOTTOM, fill=tk.X, before=self.tabla) 

    def limpiar_y_cargar(self, id_paciente):
        """Limpia la tabla y carga las tensiones del paciente seleccionado"""
        for i in self.tabla.get_children(): 
            self.tabla.delete(i)
        
        tensiones = self.controlador.repo_tensiones.obtener_por_paciente(id_paciente)
        
        for t in tensiones:
            self.tabla.insert("", tk.END, values=(t.fecha, t.sistolica, t.diastolica))

    def actualizar_texto_media(self, mensaje):
        """El controlador llamará a este método pasándole el string."""
        self.lbl_media.config(text=mensaje)