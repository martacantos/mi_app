from dependencias.tensiones import Tension
from bson import ObjectId

class TensionRepository:
    def __init__(self, db):
        self.coleccion = db["tensiones"]

    def obtener_por_paciente(self, id_paciente):
        # Creamos la consulta flexible
        query = {
            "$or": [
                {"id_paciente": str(id_paciente)},
                {"id_paciente": ObjectId(id_paciente) if ObjectId.is_valid(id_paciente) else None}
            ]
        }
        
        documentos = self.coleccion.find(query)
        # Usamos nuestro "traductor" from_dict para devolver objetos Tension
        return [Tension.from_dict(doc) for doc in documentos]
    
    def obtener_todas_altas(self, limite_sistolica=140):
        # 1. La consulta correcta usando la ruta de tu BD: "valores.sistolica"
        query = {"valores.sistolica": {"$gt": limite_sistolica}}
        
        # 2. Ejecutamos la búsqueda
        documentos = self.coleccion.find(query)
        
        # 3. Convertimos a lista de objetos usando el modelo
        resultados = []
        for doc in documentos:
            obj = Tension.from_dict(doc)
            if obj:
                resultados.append(obj)
        
        return resultados 