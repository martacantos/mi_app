import tkinter as tk
from tkinter import ttk

class VistaMedico(ttk.Frame):
    def __init__(self, parent, controlador):
        # 1. Aplicamos el estilo del contenedor principal
        super().__init__(parent, style="FondoClinico.TFrame")
        self.controlador = controlador
        
        # Guardamos tus colores para los Label puros si hacen falta
        self.COLOR_FONDO = "#abd5fe"
        self.COLOR_NAVBAR = "#1e3a8a"

        # 2. Configuración de estilos específicos de ttk para esta vista
        self.style = ttk.Style()
        
        # Estilo para las etiquetas de texto con tu color institucional
        self.style.configure("MedicoTitulo.TLabel", 
                             background=self.COLOR_FONDO, 
                             foreground=self.COLOR_NAVBAR, 
                             font=("Arial", 14, "bold"))
        
        self.style.configure("MedicoStandard.TLabel", 
                             background=self.COLOR_FONDO, 
                             foreground="#1e293b", 
                             font=("Arial", 10))

        # --- COMPONENTES VISUALES CON ESTILO TTK ---
        
        ttk.Label(self, text="🩺 PANEL MÉDICO - ESTUDIO Y PRESCRIPCIÓN DE TOMAS", 
                  style="MedicoTitulo.TLabel").pack(pady=10)
        
        # --- SECCIÓN 1: Formulario para planificar tomas recurrentes (Apartado E2) ---
        frame_prescripcion = ttk.LabelFrame(self, text="📋 Prescribir Tomas Recurrentes de Enfermería")
        frame_prescripcion.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(frame_prescripcion, text="ID Paciente:", style="MedicoStandard.TLabel").grid(row=0, column=0, padx=5, pady=5)
        self.entry_id_p = ttk.Entry(frame_prescripcion)
        self.entry_id_p.grid(row=0, column=1, padx=5, pady=5)
        
        ttk.Label(frame_prescripcion, text="Patrón (diaria/semanal):", style="MedicoStandard.TLabel").grid(row=0, column=2, padx=5, pady=5)
        self.entry_patron = ttk.Entry(frame_prescripcion)
        self.entry_patron.grid(row=0, column=3, padx=5, pady=5)
        
        ttk.Label(frame_prescripcion, text="Repeticiones:", style="MedicoStandard.TLabel").grid(row=1, column=0, padx=5, pady=5)
        self.entry_repeticiones = ttk.Entry(frame_prescripcion, width=10)
        self.entry_repeticiones.grid(row=1, column=1, padx=5, pady=5)
        
        ttk.Button(frame_prescripcion, text="📅 Programar en Cola", 
                   command=self._solicitar_programacion).grid(row=1, column=2, columnspan=2, pady=5)

        # --- SECCIÓN 2: Consulta del Horizonte Temporal (Apartado E1) ---
        frame_estudio = ttk.LabelFrame(self, text="📊 Estudio de Tensiones (Horizonte Temporal)")
        frame_estudio.pack(fill=tk.X, padx=10, pady=10)
        
        ttk.Label(frame_estudio, text="Límite últimas 'n' tomas (vacío para todas):", style="MedicoStandard.TLabel").pack(side=tk.LEFT, padx=5, pady=5)
        self.entry_limite = ttk.Entry(frame_estudio, width=8)
        self.entry_limite.pack(side=tk.LEFT, padx=5, pady=5)
        
        ttk.Button(frame_estudio, text="🔍 Calcular Medias", 
                   command=self._solicitar_analisis).pack(side=tk.LEFT, padx=5)
        
        self.lbl_resultado_media = ttk.Label(self, text="", style="MedicoStandard.TLabel")
        self.lbl_resultado_media.pack(pady=10)

    def _solicitar_programacion(self):
        id_p = self.entry_id_p.get()
        patron = self.entry_patron.get()
        repeticiones = int(self.entry_repeticiones.get() if self.entry_repeticiones.get() else 1)
        fecha_ahora = "2026-05-22 11:00"
        self.controlador.agendar_tomas_recurrentes(id_p, fecha_ahora, patron, repeticiones)

    def _solicitar_analisis(self):
        id_p = self.entry_id_p.get()
        limite_text = self.entry_limite.get()
        limite = int(limite_text) if limite_text.isdigit() else None
        
        resultado = self.controlador.obtener_analisis_tension(id_p, limite)
        
        if resultado:
            self.lbl_resultado_media.config(
                text=f"Medias calculadas -> Sistólica: {resultado['sistolica_media']} | Diastólica: {resultado['diastolica_media']} (Tomas evaluadas: {resultado['total_tomas']})"
            )
        else:
            self.lbl_resultado_media.config(text="No se encontraron registros de tensión para este paciente.")