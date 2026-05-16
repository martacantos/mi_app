import tkinter as tk
from tkinter import ttk
from views.pacientes_riesgos_view import VistaPacientesRiesgo  # Importación interna correcta para la vista

class BotonAnalisisView(ttk.Frame):
    def __init__(self, parent, controlador):
        # Heredamos de tu configuración original manteniendo el estilo del fondo clínico
        super().__init__(parent, style="FondoClinico.TFrame")
        self.controlador = controlador

        # --- WIDGETS ---
        self.btn_analizar = tk.Button(
            self,
            text="🚨 ANALIZAR RIESGOS DE TENSIONES",
            font=("Arial", 10, "bold"),
            bg="#263ae8",              # Tu color elegido
            fg="white",                
            activebackground="#0a14d9", 
            activeforeground="white",
            bd=0,                      
            relief="flat",
            command=self._disparar_analisis_y_navegar, # <-- Apunta a la función interna de la vista
            width=32,
            cursor="hand2"             
        )
        
        # Mantenemos tu empaquetado exacto
        self.btn_analizar.pack(side=tk.RIGHT, padx=20, pady=15, ipady=8)

    def _disparar_analisis_y_navegar(self):
        """La vista pide datos puros al controlador y redibuja la pantalla de alertas usando main_view"""
        # 1. Le pedimos al controlador que procese y nos devuelva la lista de Pydantic
        pacientes_riesgo = self.controlador.ejecutar_analisis_completo()
        
        # 2. Si hay datos válidos, recuperamos el contenedor desde el controlador y pintamos
        if pacientes_riesgo:
            # Usamos la variable real de tu controlador: self.controlador.main_view
            contenedor = self.controlador.main_view.contenedor_vistas
            
            # Limpiamos el contenedor principal donde se muestran las tablas
            for child in contenedor.winfo_children():
                child.destroy()
            
            # Instanciamos la nueva vista de riesgos pasándole el contenedor principal
            vista_alertas = VistaPacientesRiesgo(contenedor, self.controlador)
            vista_alertas.pack(fill="both", expand=True, padx=15, pady=15)
            
            # Cargamos los datos limpios en la tabla de riesgo
            vista_alertas.cargar_reportes(pacientes_riesgo)