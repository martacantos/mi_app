import tkinter as tk
from tkinter import ttk

class VistaPacientesRiesgo(ttk.Frame): # <-- Cambiado a Frame plano para eliminar el marco gris
    def __init__(self, parent, controlador):
        # Heredamos usando el estilo clínico plano azul
        super().__init__(parent, style="FondoClinico.TFrame")
        self.controlador = controlador

        # Ponemos un título de texto moderno en lugar del borde del LabelFrame
        self.lbl_titulo = tk.Label(
            self, 
            text="🚨 ALERTAS DE RIESGO HIPERTENSIVO", 
            font=("Arial", 11, "bold"), 
            bg="#abd5fe", 
            fg="#1e3a8a"
        )
        self.lbl_titulo.pack(anchor="w", pady=(5, 10))

        # Contenedor interno para organizar tabla + scrollbar
        marco_interno = ttk.Frame(self, style="FondoClinico.TFrame")
        marco_interno.pack(fill=tk.BOTH, expand=True)

        # 1. Definimos las columnas según el ReporteRiesgoSchema
        columnas = ("ID", "Paciente", "SYS Max", "DIA Max", "Nivel", "Alerta")
        self.tabla = ttk.Treeview(marco_interno, columns=columnas, show="headings")
        
        self.tabla.heading("ID", text="ID")
        self.tabla.heading("Paciente", text="Paciente")
        self.tabla.heading("SYS Max", text="SYS Max")
        self.tabla.heading("DIA Max", text="DIA Max")
        self.tabla.heading("Nivel", text="Nivel de Riesgo")
        self.tabla.heading("Alerta", text="Mensaje de Alerta")

        self.tabla.column("ID", width=0, minwidth=0, stretch=tk.NO) 
        
        # Repartimos anchos y alineaciones estratégicas
        self.tabla.column("Paciente", width=180, anchor="w")      
        self.tabla.column("SYS Max", width=80, anchor="center")    
        self.tabla.column("DIA Max", width=80, anchor="center")    
        self.tabla.column("Nivel", width=140, anchor="w")    
        self.tabla.column("Alerta", width=280, anchor="w")         

        # 3. Añadimos el scrollbar
        scrollbar = ttk.Scrollbar(marco_interno, orient="vertical", command=self.tabla.yview)
        self.tabla.configure(yscrollcommand=scrollbar.set)
        
        # Empaquetamos todo en su sitio
        self.tabla.pack(side="left", fill=tk.BOTH, expand=True)
        scrollbar.pack(side="right", fill="y")

        # Configuración de colores para las filas
        self.tabla.tag_configure("tag_alto", foreground="#dc2626", font=("Arial", 10, "bold"))   
        self.tabla.tag_configure("tag_medio", foreground="#d97706", font=("Arial", 10, "bold"))  
        self.tabla.tag_configure("tag_bajo", foreground="#16a34a", font=("Arial", 10, "bold"))   

    def cargar_reportes(self, lista_reportes):
        """Recibe la lista de objetos ReporteRiesgoSchema (Pydantic)."""
        for i in self.tabla.get_children():
            self.tabla.delete(i)
            
        for r in lista_reportes:
            riesgo_crudo = str(r.nivel_riesgo).strip().lower()

            if "crisis" in riesgo_crudo:
                nivel_visual = "● Crisis Hipertensiva"
                tag_final = "tag_alto"   
            elif "alto" in riesgo_crudo:
                nivel_visual = "● Riesgo Alto"
                tag_final = "tag_medio"  
            else:
                nivel_visual = "● Riesgo Moderado"
                tag_final = "tag_bajo"   
            
            self.tabla.insert("", tk.END, values=(
                r.id_paciente, 
                r.nombre_completo, 
                f"{r.sistolica_max} mmHg", 
                f"{r.diastolica_max} mmHg", 
                nivel_visual, 
                r.mensaje_alerta
            ),
            tags=(tag_final,)
            )