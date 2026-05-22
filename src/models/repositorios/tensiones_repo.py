from models.esquemas.tensiones_esquema import TensionSchema
from bson import ObjectId

class TensionRepository:
    def __init__(self, db):
        self.coleccion = db["tensiones"]

    def obtener_todas(self):
        # Consulta de todas las tomas del centro
        documentos = self.coleccion.find()
        return [TensionSchema.model_validate(doc) for doc in documentos]

    def obtener_por_id(self, id_documento):
        # Consulta de una toma particular usando el _id real de Mongo
        doc = self.coleccion.find_one({"_id": ObjectId(id_documento) if isinstance(id_documento, str) else id_documento})
        return TensionSchema.model_validate(doc) if doc else None

    def obtener_por_paciente(self, id_paciente):
        # Filtra las tomas buscando estrictamente por id_paciente
        documentos = self.coleccion.find({"id_paciente": str(id_paciente)}).sort("fecha", -1)
        return [TensionSchema.model_validate(doc) for doc in documentos]

    def alta_toma(self, datos_toma: dict):
        # Alta de una toma
        self.coleccion.insert_one(datos_toma)

    def modificacion_toma(self, id_documento, datos_nuevos: dict):
        # Modificación de una toma usando su _id
        self.coleccion.update_one(
            {"_id": ObjectId(id_documento) if isinstance(id_documento, str) else id_documento},
            {"$set": datos_nuevos}
        )

    def baja_toma(self, id_documento):
        # Baja de una toma usando su _id
        self.coleccion.delete_one({"_id": ObjectId(id_documento) if isinstance(id_documento, str) else id_documento})

    def obtener_todas_altas(self, limite):
        # Tu método de análisis original directo
        query = {"valores.sistolica": {"$gte": limite}}
        cursor_busqueda = self.coleccion.find(query)
        return [TensionSchema.model_validate(doc) for doc in cursor_busqueda]