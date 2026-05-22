from models.esquemas.pacientes_esquema import PacienteSchema

class PacienteRepository:
    def __init__(self, db):
        self.coleccion = db["pacientes"]

    def obtener_todos(self):
        documentos = self.coleccion.find()
        return [PacienteSchema(**doc) for doc in documentos]

    def obtener_por_id(self, id_p):
        doc = self.coleccion.find_one({"_id": str(id_p)})
        if doc:
            return PacienteSchema(**doc)
        return None

    def crear(self, datos_paciente: dict):
        """Inserta un nuevo paciente en la colección usando su propio ID como _id"""
        # Aseguramos que el ID del paciente sea la clave primaria de Mongo (_id)
        if "id_paciente" in datos_paciente and "_id" not in datos_paciente:
            datos_paciente["_id"] = str(datos_paciente["id_paciente"])
            
        self.coleccion.insert_one(datos_paciente)

    def actualizar(self, id_p, datos_nuevos: dict):
        """Modifica los datos de un paciente existente"""
        self.coleccion.update_one(
            {"_id": str(id_p)},
            {"$set": datos_nuevos}
        )

    def eliminar(self, id_p):
        """Elimina físicamente a un paciente por su ID"""
        self.coleccion.delete_one({"_id": str(id_p)})