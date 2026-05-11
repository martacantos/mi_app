import tkinter as tk
from tkinter import ttk

class VistaPacientes(ttk.LabelFrame):
    def __init__(self, parent, coleccion, funcion_al_clicar, controlador):
        super().__init__(parent, text=" Pacientes ", padding=10)
        self.coleccion = coleccion
        self.aviso_main = funcion_al_clicar
        self.controlador = controlador

        self.tabla = ttk.Treeview(self, columns=("Nombre", "Apellido"), show="headings")
        self.tabla.heading("Nombre", text="Nombre")
        self.tabla.heading("Apellido", text="Apellido")
        self.tabla.pack(fill=tk.BOTH, expand=True)

        self.tabla.bind("<<TreeviewSelect>>", self._on_select)
        self.cargar_datos()
        # Le decimos a la tabla que cuando cambie la selección (clic), ejecute nuestra función
        self.tabla.bind("<<TreeviewSelect>>", self._al_seleccionar_fila)

    def _al_seleccionar_fila(self, event):
        seleccion = self.tabla.selection()
        if seleccion:
            # Obtenemos los datos de la fila seleccionada
            item = self.tabla.item(seleccion[0])
            valores = item['values']
            
            if valores:
                # El ID es el primer valor (índice 0)
                id_paciente = valores[0]
                
                # Llamamos al método del controlador que gestiona todo el proceso
                self.controlador.gestionar_cambio_paciente(id_paciente)

    def cargar_datos(self):
        for p in self.coleccion.find():
            self.tabla.insert("", tk.END, iid=str(p["_id"]), values=(p["nombre"], p["apellido"]))

    def _on_select(self, event):
        seleccion = self.tabla.selection()
        if seleccion:
            # Le pasamos el ID del paciente al main
            self.aviso_main(seleccion[0])
            import tkinter as tk
from tkinter import ttk

class VistaPacientes(ttk.LabelFrame):
    def __init__(self, parent, coleccion, funcion_al_clicar):
        super().__init__(parent, text=" Pacientes ", padding=10)
        self.coleccion = coleccion
        self.aviso_al_jefe = funcion_al_clicar # El teléfono del jefe

        self.tabla = ttk.Treeview(self, columns=("Nombre", "Apellido"), show="headings")
        self.tabla.heading("Nombre", text="Nombre")
        self.tabla.heading("Apellido", text="Apellido")
        self.tabla.pack(fill=tk.BOTH, expand=True)

        self.tabla.bind("<<TreeviewSelect>>", self._on_select)
        self.cargar_datos()

    def cargar_datos(self):
        for p in self.coleccion.find():
            self.tabla.insert("", tk.END, iid=str(p["_id"]), values=(p["nombre"], p["apellido"]))

    def _on_select(self, event):
        seleccion = self.tabla.selection()
        if seleccion:
            # Le pasamos el ID del paciente al main
            self.aviso_al_jefe(seleccion[0])