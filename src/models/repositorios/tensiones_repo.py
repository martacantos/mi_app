from models.esquemas.tensiones_esquema import TensionSchema
from bson import ObjectId

class TensionRepository:
    def __init__(self, db):
        self.coleccion = db["tensiones"]

    def obtener_por_paciente(self, id_paciente):
        query = {
            "$or": [
                {"id_paciente": str(id_paciente)},
                {"id_paciente": ObjectId(id_paciente) if ObjectId.is_valid(id_paciente) else None}
            ]
        }
        documentos = self.coleccion.find(query)
        return [TensionSchema(**doc) for doc in documentos]

    def obtener_todas_altas(self, limite):
       
        query = {"valores.sistolica": {"$gte": limite}}
        
        cursor_busqueda = self.coleccion.find(query)
        
        # Gracias al 'extraer_valores' que pusimos en el Schema, 
        # Pydantic sabrá convertir esto correctamente.
        return [TensionSchema(**doc) for doc in cursor_busqueda]