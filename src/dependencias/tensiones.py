class Tension:  # <--- ESTE ES EL NOMBRE DE CLASE QUE DEBES MIRAR
    def __init__(self, id_paciente, sistolica, diastolica, fecha=None, id_mongo=None):
        self.id = str(id_mongo) if id_mongo else None
        self.id_paciente = str(id_paciente)
        self.sistolica = int(sistolica)
        self.diastolica = int(diastolica)
        self.fecha = fecha
        self.sistolica = int(sistolica)

    @staticmethod
    def from_dict(doc):
            if not doc: return None
            
            # OJO AQUÍ: Tu base de datos usa 'id_paciente' y 'valores'
            # Suponiendo que 'valores' es un diccionario {'sistolica': 140, 'diastolica': 90}
            valores = doc.get("valores", {})
            
            return Tension(
                id_paciente = doc.get("id_paciente"), # Cambiado de paciente_id a id_paciente
                sistolica = valores.get("sistolica", 0), 
                diastolica = valores.get("diastolica", 0),
                fecha = doc.get("fecha"),
                id_mongo = doc.get("_id")
            )