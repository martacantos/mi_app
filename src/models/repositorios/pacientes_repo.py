from models.esquemas.pacientes_esquema import PacienteSchema

class PacienteRepository:
    def __init__(self, db):
        self.coleccion = db["pacientes"]

    def obtener_todos(self):
        documentos = self.coleccion.find()
        # Convertimos cada doc de Mongo a nuestro Esquema
        return [PacienteSchema(**doc) for doc in documentos]

    def obtener_por_id(self, id_p):
        doc = self.coleccion.find_one({"_id": str(id_p)})
        
        if doc:
            return PacienteSchema(**doc)
        return None