from datetime import datetime

class Tension:
    def __init__(self, paciente_id, sistolica, diastolica, fecha=None, id_mongo=None):
        self.id = str(id_mongo) if id_mongo else None
        self.paciente_id = str(paciente_id) # Relación con el paciente
        self.sistolica = int(sistolica)
        self.diastolica = int(diastolica)
        self.fecha = fecha if fecha else datetime.now()

    def to_dict(self):
        return {
            "paciente_id": self.paciente_id,
            "sistolica": self.sistolica,
            "diastolica": self.diastolica,
            "fecha": self.fecha
        }

    @staticmethod
    def from_dict(data):
        return Tension(
            id_mongo=data.get("_id"),
            paciente_id=data.get("paciente_id"),
            sistolica=data.get("sistolica"),
            diastolica=data.get("diastolica"),
            fecha=data.get("fecha")
        )