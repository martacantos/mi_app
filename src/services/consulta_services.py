from esquemas.reporte_riesgo_esquema import ReporteRiesgoSchema

class ConsultaService:
    def __init__(self, pacientes_repo, tensiones_repo):
        self.repo_p = pacientes_repo
        self.repo_t = tensiones_repo

    def obtener_pacientes_con_riesgo(self, limite_sistolica=140):
        """
        Busca todas las tensiones que superen el límite.
        Identifica a qué pacientes pertenecen.
        Devuelve la lista de objetos ReporteRiesgoSchema ordenados de forma estable.
        """
        reportes_finales = []

        # 1. Obtenemos las tensiones altas desde el repo
        tensiones_altas = self.repo_t.obtener_todas_altas(limite_sistolica)
        
        # 2. Sacamos los IDs de los pacientes (usamos un set para evitar duplicados)
        ids_pacientes_riesgo = {t.id_paciente for t in tensiones_altas}
        
        # 3. Procesamos CADA paciente
        for p_id in ids_pacientes_riesgo:
            paciente = self.repo_p.obtener_por_id(p_id)
            if paciente:
                # Obtenemos todas las tensiones de ESTE paciente específico
                tensiones_paciente = self.repo_t.obtener_por_paciente(p_id)
                
                if tensiones_paciente:
                    max_sistolica = max(t.sistolica for t in tensiones_paciente)
                    max_diastolica = max(t.diastolica for t in tensiones_paciente)
                    
                    # Decidimos el nivel de riesgo según su pico más alto
                    if max_sistolica >= 180 or max_diastolica >= 120:
                        nivel = "Crisis Hipertensiva"  # Simplificado para que coincida con el Tag visual de riesgos
                        msg = "¡Alerta urgente! Requiere atención médica inmediata."
                    elif max_sistolica >= 160 or max_diastolica >= 100:
                        nivel = "Riesgo Alto" # Simplificado para que coincida con el Tag visual de riesgos
                        msg = "Valores muy elevados. Control estricto necesario."
                    else:
                        nivel = "Riesgo Moderado"  # Simplificado para que coincida con el Tag visual de riesgos
                        msg = "Tensión superior a los límites recomendados."
                    
                    # Creamos el DTO real usando el esquema Pydantic
                    reporte = ReporteRiesgoSchema(
                        id_paciente=str(paciente.id),
                        nombre_completo=paciente.nombre_completo, 
                        sistolica_max=max_sistolica,
                        diastolica_max=max_diastolica,
                        nivel_riesgo=nivel,
                        mensaje_alerta=msg
                    )
                    reportes_finales.append(reporte)
            
        # Ordenamos la lista final alfabéticamente por el nombre del paciente antes de enviarla.
        # Esto garantiza que los datos NUNCA se crucen ni bailen de posición.
        reportes_finales.sort(key=lambda r: r.nombre_completo)
        
        return reportes_finales

    def calcular_media_tension(self, id_paciente):
        """Calcula la media de un paciente específico usando Pydantic objects"""
        tensiones = self.repo_t.obtener_por_paciente(id_paciente)
        
        if not tensiones:
            return None 
            
        sistolica_total = sum(t.sistolica for t in tensiones)
        diastolica_total = sum(t.diastolica for t in tensiones)
        count = len(tensiones)
        
        return round(sistolica_total / count, 1), round(diastolica_total / count, 1)