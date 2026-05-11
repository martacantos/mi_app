
class ConsultaService:
    def __init__(self, pacientes_repo, tensiones_repo):
        self.repo_p = pacientes_repo
        self.repo_t = tensiones_repo

    def obtener_pacientes_con_riesgo(self, limite_sistolica=140):
        """
        Busca todas las tensiones que superen el límite.
        Identifica a qué pacientes pertenecen.
        Devuelve la lista de objetos Paciente únicos que están en riesgo.
        """
        # 1. Obtenemos las tensiones altas desde el repo
        tensiones_altas = self.repo_t.obtener_todas_altas(limite_sistolica)
        
        # 2. Sacamos los IDs de los pacientes (usamos un set para no repetir pacientes)
        ids_pacientes_riesgo = {t.id_paciente for t in tensiones_altas}
        
        # 3. Buscamos los objetos Paciente completos
        pacientes_afectados = []
        for p_id in ids_pacientes_riesgo:
            paciente = self.repo_p.obtener_por_id(p_id)
            if paciente:
                pacientes_afectados.append(paciente)
                
        return pacientes_afectados

    def calcular_media_tension(self, id_paciente):
        """Calcula la media de un paciente específico"""
        tensiones = self.repo_t.obtener_por_paciente(id_paciente)
        if not tensiones:
            return 0, 0
            
        sistolica_total = sum(t.sistolica for t in tensiones)
        diastolica_total = sum(t.diastolica for t in tensiones)
        count = len(tensiones)
        
        return round(sistolica_total / count), round(diastolica_total / count)