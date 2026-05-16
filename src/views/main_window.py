import tkinter as tk
from tkinter import ttk
from controllers.app_controller import AppController

class MainWindow(tk.Frame):
    def __init__(self, parent):
        super().__init__(parent)
        self.parent = parent
        
        # Paleta de colores actualizada para un entorno moderno
        self.COLOR_FONDO = "#abd5fe"       # Azul claro clínico de fondo
        self.COLOR_NAVBAR = "#1e3a8a"      # Azul oscuro institucional para la barra superior
        self.COLOR_BOTON_NAV = "#2563eb"   # Azul intermedio para botones de navegación
        self.COLOR_BOTON = "#3b82f6"       # Azul moderno para botón de inicio
        self.COLOR_TEXTO_BTN = "white"

        # La Vista crea al Controlador y se le pasa a sí misma
        self.controlador = AppController(self)

        # 1. Configuración de la ventana raíz
        self.parent.title("Sistema de Gestión Médica - Control de Hipertensión")
        self.parent.geometry("1200x700")
        self.parent.configure(bg=self.COLOR_FONDO)
        self.pack(fill=tk.BOTH, expand=True)

        # 2. Configuración del Estilo Visual de ttk
        self.style = ttk.Style()
        self.style.theme_use('clam')
        self.style.configure("FondoClinico.TFrame", background=self.COLOR_FONDO)

        self.style.configure("TFrame", background=self.COLOR_FONDO, borderwidth=0, relief="flat")
        
        self.style.configure("Treeview", 
                             rowheight=28, 
                             background="white", 
                             fieldbackground="white",
                             foreground="#334155",
                             font=("Arial", 10))
                    
                             
        self.style.map("Treeview", foreground=[("selected", "white")])
        self.style.configure("Treeview.Heading", 
                             background="#e2e8f0", 
                             foreground="#0f172a", 
                             font=("Arial", 10, "bold"),
                             borderwidth=0)
        
        
        # 3. ─── NUEVA BARRA DE NAVEGACIÓN SUPERIOR (NAVBAR) ───
        self.navbar = tk.Frame(self, bg=self.COLOR_NAVBAR, height=50)
        self.navbar.pack(side=tk.TOP, fill=tk.X)
        self.navbar.pack_propagate(False) # Evita que se encoja al meter botones

        # Título de la App en el Navbar (Izquierda)
        self.lbl_app_titulo = tk.Label(
            self.navbar, 
            text="🏥 GESTIÓN MODULAR", 
            font=("Arial", 11, "bold"), 
            bg=self.COLOR_NAVBAR, 
            fg="white"
        )
        self.lbl_app_titulo.pack(side=tk.LEFT, padx=20)

        # Botón de Salir (Derecha)
        self.btn_nav_salir = tk.Button(
            self.navbar,
            text="🚪 Salir",
            font=("Arial", 9, "bold"),
            bg="#dc2626", # Rojo sutil de alerta para el botón de apagado
            fg="white",
            bd=0,
            relief="flat",
            activebackground="#b91c1c",
            activeforeground="white",
            command=self.parent.quit,
            padx=15,
            cursor="hand2"
        )
        self.btn_nav_salir.pack(side=tk.RIGHT, fill=tk.Y, padx=0)

        # Botón para Ver Tablas de Pacientes (Derecha, al lado de salir)
        self.btn_nav_tablas = tk.Button(
            self.navbar,
            text="📋 Ver Tablas Pacientes",
            font=("Arial", 9, "bold"),
            bg=self.COLOR_BOTON_NAV,
            fg="white",
            bd=0,
            relief="flat",
            activebackground="#1d4ed8",
            activeforeground="white",
            command=self.controlador.mostrar_vista_tablas,
            padx=15,
            cursor="hand2"
        )
        self.btn_nav_tablas.pack(side=tk.RIGHT, fill=tk.Y, padx=1)

        # 🏠 BOTÓN: Inicio 
        self.btn_nav_inicio = tk.Button(
            self.navbar,
            text="🏠 Inicio",
            font=("Arial", 9, "bold"),
            bg=self.COLOR_BOTON_NAV,
            fg="white",
            bd=0,
            relief="flat",
            activebackground="#1d4ed8",
            activeforeground="white",
            command=self.controlador.volver_al_inicio, # <-- Llama a la función del controlador
            padx=15,
            cursor="hand2"
        )
        self.btn_nav_inicio.pack(side=tk.RIGHT, fill=tk.Y, padx=1)
        
        # Efecto Hover para los botones del Navbar (opcional, los hace más dinámicos)
        self.btn_nav_tablas.bind("<Enter>", lambda e: self.btn_nav_tablas.config(bg="#1d4ed8"))
        self.btn_nav_tablas.bind("<Leave>", lambda e: self.btn_nav_tablas.config(bg=self.COLOR_BOTON_NAV))

        # 4. Contenedor donde se montarán las vistas debajo de la barra
        self.contenedor_vistas = ttk.Frame(self, style="FondoClinico.TFrame")
        self.contenedor_vistas.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

        # BOTÓN GRANDE EN EL MEDIO (Pantalla de inicio)
        self.frame_inicio = ttk.Frame(self.contenedor_vistas, style="FondoClinico.TFrame")
        self.frame_inicio.place(relx=0.5, rely=0.5, anchor=tk.CENTER)

        self.style.configure("Panedwindow", background="#abd5fe", borderwidth=0, sashwidth=4)
        self.style.configure("TPanedwindow", background="#abd5fe", borderwidth=0, sashwidth=4)

        self.lbl_bienvenida = tk.Label(
            self.frame_inicio, 
            text="Sistema de Gestión de Hipertensión", 
            font=("Arial", 25, "bold"), 
            bg=self.COLOR_FONDO, 
            fg="#1e293b"
        )
        self.lbl_bienvenida.pack(pady=(0, 15))

        self.btn_grande = tk.Button(
            self.frame_inicio, 
            text="VER LISTADO DE PACIENTES", 
            font=("Arial", 11, "bold"),
            bg=self.COLOR_BOTON,
            fg=self.COLOR_TEXTO_BTN,
            activebackground="#2563eb",
            activeforeground="white",
            bd=0,
            command=self.controlador.mostrar_vista_tablas,
            width=30,
            cursor="hand2"
        )
        self.btn_grande.pack(pady=20, ipady=12)