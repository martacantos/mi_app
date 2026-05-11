import tkinter as tk
from tkinter import ttk
from db import conectar_db
from views.main_window import MainWindow
from views.pacientes_view import VistaPacientes
from views.tensiones_view import VistaTensiones
from models.repositorios.pacientes_repo import PacienteRepository
from models.repositorios.tensiones_repo import TensionRepository
from services.consulta_services import ConsultaService
from views.boton_analisis_view import BotonAnalisisView

class AppController:
    def __init__(self, root):
        
        self.root = root
        self.db = conectar_db()
        
        # INICIALIZAMOS LOS REPOS
        self.repo_pacientes = PacienteRepository(self.db)
        self.repo_tensiones = TensionRepository(self.db)

        # 2. Servicios (inyectamos los repos)
        self.consulta_service = ConsultaService(self.repo_pacientes, self.repo_tensiones)

        # 2. Referencias a las vistas (empezamos vacíos)
        self.v_pacientes = VistaPacientes
        self.v_tensiones = VistaTensiones

        # 3. Lanzar la Vista Principal (el marco con el menú y botón grande)
        # Le pasamos 'self' para que la vista pueda llamar a nuestros métodos
        self.main_view = MainWindow(self.root, self)
        self.main_view.pack(fill=tk.BOTH, expand=True)

    def ejecutar_analisis_completo(self):
        """
        Esta función conecta la VISTA con el SERVICIO.
        Recibe el clic del botón y muestra el resultado al usuario.
        """
            
        from tkinter import messagebox

        # 1. Le pedimos al Servicio que haga el trabajo 
        pacientes_riesgo = self.consulta_service.obtener_pacientes_con_riesgo(140)

        # 2. El controlador decide CÓMO mostrar esa información
        if not pacientes_riesgo:
            # Si la lista está vacía, avisamos que todo está bien
            messagebox.showinfo(
                "Resultado del Análisis", 
                "No se han detectado pacientes con tensión alta (Sistólica > 140)."
            )
        else:
            # Si hay pacientes, montamos un texto bonito para la alerta
            mensaje = "⚠️ ATENCIÓN: Pacientes en riesgo detectados:\n\n"
            for p in pacientes_riesgo:
                mensaje += f"• {p.nombre} {p.apellido}\n"
            
            mensaje += "\nSe recomienda revisar sus últimas mediciones."
            
            # Lanzamos una ventana de advertencia
            messagebox.showwarning("Alerta de Salud", mensaje)

    def mostrar_vista_tablas(self):
        # A. Limpieza total de lo que hubiera antes
        for widget in self.main_view.contenedor_vistas.winfo_children():
            widget.destroy()

        # B. PRIMERO EL BOTÓN (Abajo)
        # Lo creamos e instanciamos con (self.main_view.contenedor_vistas, self)
        self.panel_boton = BotonAnalisisView(self.main_view.contenedor_vistas, self)
        self.panel_boton.pack(side=tk.BOTTOM, fill=tk.X)

        # C. LUEGO EL DIVISOR DE TABLAS (Arriba)
        pw = ttk.PanedWindow(self.main_view.contenedor_vistas, orient=tk.HORIZONTAL)
        # expand=True hace que use todo el espacio que NO use el botón
        pw.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=10, pady=5)

        # D. INSTANCIAR LAS TABLAS DENTRO DEL DIVISOR (pw)
        self.v_tensiones = VistaTensiones(pw, self.db["tensiones"])
        self.v_pacientes = VistaPacientes(
            pw, 
            self.db["pacientes"], 
            self.v_tensiones.limpiar_y_cargar
        )

        # E. AÑADIR SOLO LAS TABLAS AL DIVISOR
        pw.add(self.v_pacientes, weight=1)
        pw.add(self.v_tensiones, weight=2)
        
    def actualizar_media_seleccionado(self, id_paciente):
        # El service da los datos brutos
        resultado = self.consulta_service.calcular_media_tension(id_paciente)
        
        if resultado is None:
            mensaje = "Sin mediciones registradas."
        else:
            media_s, media_d = resultado
            # El CONTROLADOR redacta el mensaje
            mensaje = f"📊 Media actual: {media_s} / {media_d} mmHg"
        
        # El controlador le ordena a la vista que lo pinte
        self.v_tensiones.mostrar_resumen_media(mensaje)