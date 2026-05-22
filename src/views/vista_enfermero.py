import tkinter as tk
from tkinter import ttk

class VistaEnfermero(ttk.Frame):
    def __init__(self, parent, controlador):
        # Aplicamos el estilo del contenedor principal
        super().__init__(parent, style="FondoClinico.TFrame")
        self.controlador = controlador
        
        self.COLOR_FONDO = "#abd5fe"
        self.COLOR_NAVBAR = "#1e3a8a"

        # Configuración de estilos ttk
        self.style = ttk.Style()
        self.style.configure("EnfermeroTitulo.TLabel", 
                             background=self.COLOR_FONDO, 
                             foreground=self.COLOR_NAVBAR, 
                             font=("Arial", 14, "bold"))
        
        self.style.configure("EnfermeroStandard.TLabel", 
                             background=self.COLOR_FONDO, 
                             foreground="#1e293b", 
                             font=("Arial", 10))

        # --- COMPONENTES VISUALES ---
        ttk.Label(self, text="💉 PANEL DE ENFERMERÍA - COLA DE TRABAJO Y REGISTRO", 
                  style="EnfermeroTitulo.TLabel").pack(pady=10)
        
        # Tabla Treeview para la lista de espera (Usa los estilos globales ya definidos en MainWindow)
        ttk.Label(self, text="Pacientes en Cola de Espera (Enfermería):", style="EnfermeroStandard.TLabel").pack(anchor=tk.W, padx=10)
        
        self.tabla_cola = ttk.Treeview(self, columns=("Paciente", "Fecha", "Estado"), show="headings", height=8)
        self.tabla_cola.heading("Paciente", text="ID Paciente")
        self.tabla_cola.heading("Fecha", text="Fecha Programada")
        self.tabla_cola.heading("Estado", text="Estado Cita")
        self.tabla_cola.pack(fill=tk.X, padx=10, pady=5)
        
        # Formulario para anotar la toma realizada dentro de un LabelFrame de ttk
        frame_toma = ttk.LabelFrame(self, text=" 🩺 Registrar Nueva Toma de Tensión ")
        frame_toma.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(frame_toma, text="Sistólica:", style="EnfermeroStandard.TLabel").grid(row=0, column=0, padx=5, pady=5)
        self.entry_sys = ttk.Entry(frame_toma, width=10)
        self.entry_sys.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(frame_toma, text="Diastólica:", style="EnfermeroStandard.TLabel").grid(row=0, column=2, padx=5, pady=5)
        self.entry_dia = ttk.Entry(frame_toma, width=10)
        self.entry_dia.grid(row=0, column=3, padx=5, pady=5)
        
        ttk.Button(frame_toma, text="💾 Guardar Medición y Atender Cita", 
                   command=self._registrar_y_atender).grid(row=0, column=4, padx=10, pady=5)

    def _registrar_y_atender(self):
        sys = self.entry_sys.get()
        dia = self.entry_dia.get()
        # self.controlador.registrar_toma_enfermeria(sys, dia)
        # Aquí se llamará al controlador para hacer el alta_toma en el repo y modificar_estado_cita