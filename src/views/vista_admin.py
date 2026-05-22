import tkinter as tk
from tkinter import ttk

class VistaAdmin(ttk.Frame):
    def __init__(self, parent, controlador):
        # Aplicamos el estilo del contenedor principal
        super().__init__(parent, style="FondoClinico.TFrame")
        self.controlador = controlador
        
        self.COLOR_FONDO = "#abd5fe"
        self.COLOR_NAVBAR = "#1e3a8a"

        # Configuración de estilos ttk
        self.style = ttk.Style()
        self.style.configure("AdminTitulo.TLabel", 
                             background=self.COLOR_FONDO, 
                             foreground=self.COLOR_NAVBAR, 
                             font=("Arial", 14, "bold"))
        
        self.style.configure("AdminStandard.TLabel", 
                             background=self.COLOR_FONDO, 
                             foreground="#1e293b", 
                             font=("Arial", 10))

        # --- COMPONENTES VISUALES ---
        ttk.Label(self, text="🛡️ PANEL DE ADMINISTRADOR - GESTIÓN DE PACIENTES (CRUD)", 
                  style="AdminTitulo.TLabel").pack(pady=10)
        
        # Formulario básico funcional dentro de un LabelFrame de ttk
        frame_form = ttk.LabelFrame(self, text=" Datos del Paciente ")
        frame_form.pack(pady=10, padx=10, fill=tk.X)
        
        ttk.Label(frame_form, text="ID Paciente:", style="AdminStandard.TLabel").grid(row=0, column=0, padx=5, pady=5)
        self.entry_id = ttk.Entry(frame_form)
        self.entry_id.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(frame_form, text="Nombre Completo:", style="AdminStandard.TLabel").grid(row=1, column=0, padx=5, pady=5)
        self.entry_nombre = ttk.Entry(frame_form)
        self.entry_nombre.grid(row=1, column=1, padx=5, pady=5)
        
        # Contenedor para botones de acción con ttk.Frame
        frame_botones = ttk.Frame(self, style="FondoClinico.TFrame")
        frame_botones.pack(pady=10)
        
        ttk.Button(frame_botones, text="➕ Dar de Alta", command=self._ejecutar_alta).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_botones, text="✏️ Modificar", command=self._ejecutar_modificacion).pack(side=tk.LEFT, padx=5)
        ttk.Button(frame_botones, text="❌ Dar de Baja", command=self._ejecutar_baja).pack(side=tk.LEFT, padx=5)

    def _ejecutar_alta(self):
        datos = {"id_paciente": self.entry_id.get(), "nombre_completo": self.entry_nombre.get()}
        # self.controlador.crear_paciente(datos)

    def _ejecutar_modificacion(self):
        id_p = self.entry_id.get()
        datos = {"nombre_completo": self.entry_nombre.get()}
        # self.controlador.actualizar_paciente(id_p, datos)

    def _ejecutar_baja(self):
        id_p = self.entry_id.get()
        # self.controlador.eliminar_paciente(id_p)