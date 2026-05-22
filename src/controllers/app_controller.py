import tkinter as tk
from tkinter import messagebox
from db import conectar_db
from models.repositorios.pacientes_repo import PacienteRepository
from models.repositorios.tensiones_repo import TensionRepository
from models.repositorios.lista_repo import ListaRepository
from services.tension_service import TensionService
from services.lista_service import ListaService
from views.vista_admin import VistaAdmin
from views.vista_medico import VistaMedico
from views.vista_enfermero import VistaEnfermero

class AppController:
    def __init__(self, main_view):
        self.main_view = main_view
        self.root = main_view.parent
        self.db = conectar_db()
        
        # 1. Inicialización de los 3 Repositorios
        self.repo_pacientes = PacienteRepository(self.db)
        self.repo_tensiones = TensionRepository(self.db)
        self.repo_lista = ListaRepository(self.db)

        # 2. Inicialización de los 2 Servicios de Negocio
        # Pásale a cada servicio solo su repositorio correspondiente
        self.tension_service = TensionService(self.repo_tensiones)
        self.lista_service = ListaService(self.repo_lista)


    def limpiar_contenedor(self):
        """Oculta el menú de inicio y destruye subvistas activas de forma segura"""
        if self.main_view.frame_inicio.winfo_exists():
            self.main_view.frame_inicio.place_forget()

        for widget in self.main_view.contenedor_vistas.winfo_children():
            if widget != self.main_view.frame_inicio:
                widget.destroy()

    def iniciar_rol_admin(self):
        """Levanta la interfaz para el Rol Administrador (CRUD Pacientes y Consultas)"""
        self.limpiar_contenedor()
        
        # Instanciamos la nueva vista pasándole este controlador
        self.vista_activa = VistaAdmin(self.main_view.contenedor_vistas, self)
        self.vista_activa.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def iniciar_rol_medico(self):
        """Levanta la interfaz para el Rol Médico (Prescripción y Estudio con límites)"""
        self.limpiar_contenedor()
        
        self.vista_activa = VistaMedico(self.main_view.contenedor_vistas, self)
        self.vista_activa.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def iniciar_rol_enfermero(self):
        """Levanta la interfaz para el Rol Enfermero (Cola de pruebas y toma de tensión)"""
        self.limpiar_contenedor()
        
        self.vista_activa = VistaEnfermero(self.main_view.contenedor_vistas, self)
        self.vista_activa.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

    def obtener_analisis_tension(self, id_paciente: str, limite_tomas: int = None):
        """Solicita el cálculo de medias al servicio de negocio de forma limpia"""
        # Delegamos completamente el cálculo matemático en el servicio
        return self.tension_service.calcular_media_tension(id_paciente, limite_tomas)

    def agendar_tomas_recurrentes(self, id_paciente: str, fecha_inicio: str, patron: str, repeticiones: int):
        """Solicita la generación de citas repetitivas al servicio de negocio"""
        # Delegamos el bucle de fechas y la lógica en el servicio
        self.lista_service.programar_tomas_recurrentes(id_paciente, fecha_inicio, patron, repeticiones)
        messagebox.showinfo("Éxito", "Planificación de tomas de enfermería registrada con éxito.")

    def volver_al_inicio(self):
        """Limpia la pantalla y regresa al selector de roles inicial"""
        for hijo in self.main_view.contenedor_vistas.winfo_children():
            if hijo != self.main_view.frame_inicio:
                hijo.pack_forget()
                hijo.destroy()

        if self.main_view.frame_inicio.winfo_exists():
            self.main_view.frame_inicio.place(relx=0.5, rely=0.5, anchor=tk.CENTER)