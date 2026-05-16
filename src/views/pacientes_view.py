import tkinter as tk
from tkinter import ttk

class VistaPacientes(ttk.Frame): # <-- Cambiado de LabelFrame a Frame para eliminar el borde gris rígido
    def __init__(self, parent, controlador):
        # Heredamos usando el estilo clínico plano que elimina el recuadro gris antiguo
        super().__init__(parent, style="FondoClinico.TFrame")
        self.controlador = controlador

        # ADORNO: Un título limpio, plano y moderno dentro de la vista
        self.lbl_titulo = tk.Label(
            self, 
            text="📋 LISTADO DE PACIENTES", 
            font=("Arial", 10, "bold"), 
            bg="#abd5fe", # Tu COLOR_FONDO
            fg="#1e3a8a"  # Azul oscuro a juego con tu Navbar
        )
        self.lbl_titulo.pack(anchor="w", pady=(0, 8))

        # Creamos el contenedor interno para la tabla usando también el fondo clínico
        marco_interno = ttk.Frame(self, style="FondoClinico.TFrame")
        marco_interno.pack(fill=tk.BOTH, expand=True, padx=(0, 5))

        # 1. Definimos las columnas
        self.tabla = ttk.Treeview(marco_interno, columns=("ID", "Nombre", "Apellido"), show="headings")
        self.tabla.heading("ID", text="ID")
        self.tabla.heading("Nombre", text="Nombre")
        self.tabla.heading("Apellido", text="Apellido")
        
        # Ocultamos la columna ID blindándola con minwidth=0
        self.tabla.column("ID", width=0, minwidth=0, stretch=tk.NO)
        
        # Repartimos el ancho del Nombre y Apellido
        self.tabla.column("Nombre", width=180, anchor="w", stretch=tk.YES)
        self.tabla.column("Apellido", width=180, anchor="w", stretch=tk.YES)
        
        # Añadimos el scrollbar elegante integrado en el lateral derecho
        scrollbar = ttk.Scrollbar(marco_interno, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetamos la tabla a la izquierda y el scrollbar a la derecha
        self.tabla.pack(side="left", fill=tk.BOTH, expand=True)
        scrollbar.pack(side="right", fill="y")

        # 2. El sensor de clics intacto
        self.tabla.bind("<<TreeviewSelect>>", self._al_seleccionar_fila)

    def cargar_pacientes(self, lista_objetos):
        """
        Este método lo llama el Controlador. 
        Recibe una lista de objetos PacienteSchema (Pydantic).
        """
        # Limpiar la tabla antes de cargar
        for i in self.tabla.get_children():
            self.tabla.delete(i)
            
        # Insertar los objetos usando sus atributos
        for p in lista_objetos:
            self.tabla.insert("", tk.END, values=(p.id, p.nombre, p.apellido))

    def _al_seleccionar_fila(self, event):
        """Se activa al hacer clic en un paciente"""
        seleccion = self.tabla.selection()
        if seleccion:
            item = self.tabla.item(seleccion[0])
            valores = item['values']
            
            if valores:
                # El ID es el primer valor que metimos en la tabla
                id_paciente = valores[0]
                
                # Avisamos al controlador de que el paciente ha cambiado
                self.controlador.gestionar_cambio_paciente(id_paciente)