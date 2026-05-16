import tkinter as tk
from tkinter import ttk, messagebox
from db import conectar_db
from views.pacientes_view import VistaPacientes
from views.tensiones_view import VistaTensiones
from repositorios.pacientes_repo import PacienteRepository
from repositorios.tensiones_repo import TensionRepository
from services.consulta_services import ConsultaService
from views.boton_analisis_view import BotonAnalisisView
from views.pacientes_riesgos_view import VistaPacientesRiesgo

class AppController:
    def __init__(self, main_view):
        self.main_view = main_view
        self.root = main_view.parent
        self.db = conectar_db()
        
        # 1. Repositorios
        self.repo_pacientes = PacienteRepository(self.db)
        self.repo_tensiones = TensionRepository(self.db)

        # 2. Servicios
        self.consulta_service = ConsultaService(self.repo_pacientes, self.repo_tensiones)

        # 3. Vistas (inicializamos como None)
        self.v_pacientes = None
        self.v_tensiones = None


    def mostrar_vista_tablas(self):
       
        #En lugar de destruir con un bucle, ESCONDEMOS el inicio
        if self.main_view.frame_inicio.winfo_exists():
            self.main_view.frame_inicio.place_forget()

        # 2. Si ya existía un panel de botón o un divisor previo, los limpiamos
        # para que no se dupliquen si el usuario entra y sale muchas veces
        for widget in self.main_view.contenedor_vistas.winfo_children():
            if widget != self.main_view.frame_inicio:
                widget.destroy()

        # B. PANEL BOTÓN (Abajo)
        self.panel_boton = BotonAnalisisView(self.main_view.contenedor_vistas, self)
        self.panel_boton.pack(side=tk.BOTTOM, fill=tk.X)

        # C. DIVISOR DE TABLAS (Arriba)
        pw = ttk.PanedWindow(self.main_view.contenedor_vistas, orient=tk.HORIZONTAL)
        pw.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=5)

        # D. INSTANCIAR LAS TABLAS 
        # IMPORTANTE: Solo pasamos 'pw' (el padre) y 'self' (el controlador)
        self.v_tensiones = VistaTensiones(pw, self) 
        self.v_pacientes = VistaPacientes(pw, self) 

        # E. AÑADIR AL DIVISOR
        pw.add(self.v_pacientes, weight=1)
        pw.add(self.v_tensiones, weight=2)
        
        # F. CARGAR LOS DATOS (Esto es lo que hace que se vean las filas)
        # Pedimos los objetos al repo y se los mandamos a la vista
        pacientes_objetos = self.repo_pacientes.obtener_todos()
        self.v_pacientes.cargar_pacientes(pacientes_objetos)

    def gestionar_cambio_paciente(self, id_paciente):
        """Este es el método que DEBE llamar la VistaPacientes al hacer clic"""
        # 1. Actualizar la tabla de tensiones
        self.v_tensiones.limpiar_y_cargar(id_paciente)
        
        # 2. Calcular y actualizar la media
        self.actualizar_media_seleccionado(id_paciente)


    def actualizar_media_seleccionado(self, id_paciente):
        resultado = self.consulta_service.calcular_media_tension(id_paciente)
        
        if resultado is None:
            mensaje = "Sin mediciones registradas."
        else:
            media_s, media_d = resultado
            mensaje = f"📊 Media actual: {media_s} / {media_d} mmHg"
        
        self.v_tensiones.actualizar_texto_media(mensaje)

    def ejecutar_analisis_completo(self):
        
        try:
            # 1. Pedimos los datos de riesgo al servicio
            pacientes_riesgo = self.consulta_service.obtener_pacientes_con_riesgo(140)
            print(f"Pacientes encontrados: {len(pacientes_riesgo)}") 
            
            if not pacientes_riesgo:
                messagebox.showinfo("Análisis", "No se detectaron pacientes en riesgo.")
                return
            
            # Si hay pacientes, avisamos al usuario
            messagebox.showwarning("Alerta de Riesgo", f"¡Atención! Se han detectado {len(pacientes_riesgo)} pacientes con riesgo.")
            
            # === 2. Escondemos el inicio de forma segura (¡NUNCA DESTRUIR!)
            if self.main_view.frame_inicio.winfo_exists():
                self.main_view.frame_inicio.place_forget()

            # B. Limpiamos del contenedor las tablas viejas o botones antiguos, pero PROTEGIENDO el inicio
            for widget in self.main_view.contenedor_vistas.winfo_children():
                if widget != self.main_view.frame_inicio:
                    widget.destroy()

            # C. Instanciamos la vista de riesgos pasándole el contenedor y este controlador
            self.vista_riesgos = VistaPacientesRiesgo(self.main_view.contenedor_vistas, self)
            self.vista_riesgos.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
            
            # D. Le cargamos los reportes calculados
            self.vista_riesgos.cargar_reportes(pacientes_riesgo)
                
        except Exception as e:
            print(f"ERROR DENTRO DEL ANÁLISIS: {e}")

    def volver_al_inicio(self):
        """
        Limpia de la pantalla cualquier subvista activa (tablas, riesgos, etc.)
        y hace reaparecer el menú de inicio intacto.
        """
        import tkinter as tk

        # 1. Limpiamos el contenedor destruyendo solo las subvistas médicas activas
        for hijo in self.main_view.contenedor_vistas.winfo_children():
            if hijo != self.main_view.frame_inicio:
                hijo.pack_forget()
                hijo.destroy()

        # 2. Hacemos reaparecer el menú de inicio en el centro exacto
        if self.main_view.frame_inicio.winfo_exists():
            self.main_view.frame_inicio.place(relx=0.5, rely=0.5, anchor=tk.CENTER)