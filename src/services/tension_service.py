class TensionService:
    def __init__(self, tension_repo):
        # Inyección de dependencia del repositorio
        self.tension_repo = tension_repo

    def calcular_media_tension(self, id_paciente: str, limite_tomas: int = None) -> dict:
        """Calcula la media de sistólica y diastólica (global o de las últimas n tomas)"""
        tomas = self.tension_repo.obtener_por_paciente(id_paciente)
        
        # Ordenamos por fecha de la más reciente a la más antigua
        tomas.sort(key=lambda x: x.fecha, reverse=True)
        
        # Si piden un horizonte temporal de las últimas 'n' tomas, recortamos la lista
        if limite_tomas and limite_tomas > 0:
            tomas = tomas[:limite_tomas]
            
        if not tomas:
            return {"sistolica_media": 0, "diastolica_media": 0, "total_tomas": 0}
            
        total_sys = sum(t.sistolica for t in tomas)
        total_dia = sum(t.diastolica for t in tomas)
        total = len(tomas)
        
        return {
            "sistolica_media": round(total_sys / total, 1),
            "diastolica_media": round(total_dia / total, 1),
            "total_tomas": total
        }

    def obtener_ultima_toma(self, id_paciente: str):
        """Devuelve la última toma de tensión efectuada a un paciente"""
        tomas = self.tension_repo.get_por_paciente(id_paciente)
        if not tomas:
            return None
        # Ordenamos por fecha y devolvemos la más reciente
        tomas.sort(key=lambda x: x.fecha, reverse=True)
        return tomas[0]