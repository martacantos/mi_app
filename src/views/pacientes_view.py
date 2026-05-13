import tkinter as tk
from tkinter import ttk

class VistaPacientes(ttk.LabelFrame):
    def __init__(self, parent, controlador):
        # Ahora solo recibimos parent y controlador
        super().__init__(parent, text=" Pacientes ", padding=10)
        self.controlador = controlador

        # 1. Definimos las columnas (añadimos ID pero lo ocultamos o lo usamos)
        self.tabla = ttk.Treeview(self, columns=("ID", "Nombre", "Apellido"), show="headings")
        self.tabla.heading("ID", text="ID")
        self.tabla.heading("Nombre", text="Nombre")
        self.tabla.heading("Apellido", text="Apellido")
        
        # Opcional: Ocultar la columna ID para que quede más bonito
        self.tabla.column("ID", width=0, stretch=tk.NO)
        
        self.tabla.pack(fill=tk.BOTH, expand=True)

        # 2. El sensor de clics: llama a una única función interna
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