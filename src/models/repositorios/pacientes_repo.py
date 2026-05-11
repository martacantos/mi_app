from dependencias.pacientes import Paciente


class PacienteRepository:
    def __init__(self, db):
        # Recibimos la conexión de base de datos y seleccionamos la colección
        self.coleccion = db["pacientes"]

    def obtener_todos(self):
        """Trae todos los pacientes y los convierte en objetos de la clase Paciente"""
        documentos = self.coleccion.find()
        return [Paciente.from_dict(doc) for doc in documentos]

    # En pacientes_repo.py

    def obtener_por_id(self, id_paciente):
        try:
            # quitamos el ObjectId() y buscamos el ID directamente
            query = {"_id": id_paciente} 
            
            doc = self.coleccion.find_one(query)
            
            if doc:
                from dependencias.pacientes import Paciente
                return Paciente.from_dict(doc)
            return None
        except Exception as e:
            print(f"Error en repo pacientes: {e}")
            return None