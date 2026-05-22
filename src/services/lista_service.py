from datetime import datetime, timedelta

class ListaService:
    def __init__(self, lista_repo):
        # Inyección de dependencia del repositorio
        self.lista_repo = lista_repo

    def programar_tomas_recurrentes(self, id_paciente: str, fecha_inicio_str: str, tipo_patron: str, repeticiones: int):
        """
        Genera automáticamente 'n' citas de enfermería en la lista 
        según el patrón indicado ('diaria' o 'semanal')
        """
        # Formato esperado: "YYYY-MM-DD HH:MM"
        fecha_actual = datetime.strptime(fecha_inicio_str, "%Y-%m-%d %H:%M")
        
        # Determinamos los días a sumar según el patrón del enunciado
        dias_a_sumar = 1 if tipo_patron.lower() == "diaria" else 7
        
        for _ in range(repeticiones):
            nueva_cita = {
                "id_paciente": id_paciente,
                "fecha_hora": fecha_actual.strftime("%Y-%m-%d %H:%M"),
                "servicio": "enfermeria",
                "estado": "pendiente"
            }
            # Llama al repositorio exclusivo de datos para guardar la cita
            self.lista_repo.alta_cita(nueva_cita)
            
            # Incrementamos la fecha para la siguiente repetición
            fecha_actual += timedelta(days=dias_a_sumar)