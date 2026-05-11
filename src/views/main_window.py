import tkinter as tk
from tkinter import ttk

class MainWindow(tk.Frame):
    def __init__(self, parent, controlador):
        super().__init__(parent)
        
        self.parent = parent
        self.controlador = controlador # El Main que sabe conectar todo

        # 1. Configuración de la ventana raíz (parent)
        self.parent.title("Sistema de Gestión Médica Modular")
        self.parent.geometry("1200x700")

        # 2. Configuración del Estilo Visual
        self.style = ttk.Style()
        self.style.theme_use('clam')
        # Puedes añadir más personalización de estilos aquí
        self.style.configure("Treeview", rowheight=25)
        
        
        # Creamos la barra de menú
        self.barra_menu = tk.Menu(self.parent)
        self.parent.config(menu=self.barra_menu)
        
        # Sección de Navegación
        menu_archivo = tk.Menu(self.barra_menu, tearoff=0)
        self.barra_menu.add_cascade(label="Navegación", menu=menu_archivo)
        
        # Opciones del menú (Llaman a funciones del controlador)
        menu_archivo.add_command(label="Ver Tablas Pacientes", command=self.controlador.mostrar_vista_tablas)
        menu_archivo.add_separator()
        menu_archivo.add_command(label="Salir", command=self.parent.quit)

        # Contenedor donde se "montarán" las vistas (las tablas)
        self.contenedor_vistas = ttk.Frame(self)
        self.contenedor_vistas.pack(fill=tk.BOTH, expand=True)

        # BOTÓN GRANDE EN EL MEDIO (Pantalla de inicio)
        # Usamos un Frame intermedio para centrarlo
        self.frame_inicio = ttk.Frame(self.contenedor_vistas)
        self.frame_inicio.place(relx=0.5, rely=0.5, anchor=tk.CENTER) # Esto lo centra perfecto

        self.btn_grande = ttk.Button(
            self.frame_inicio, 
            text="VER LISTADO DE PACIENTES", 
            command=self.controlador.mostrar_vista_tablas,
            width=30
        )
        self.btn_grande.pack(pady=20, ipady=10) # ipady lo hace más alto

