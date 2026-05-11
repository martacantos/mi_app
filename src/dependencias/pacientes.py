class Paciente:
    def __init__(self, id_mongo, nombre, apellido, genero="No definido"):
        self.id = str(id_mongo)
        self.nombre = nombre
        self.apellido = apellido
        self.genero = genero

    @staticmethod # <--- ESTO ES VITAL
    def from_dict(doc): # <--- Asegúrate de que hay 4 espacios aquí
        if not doc:
            return None
        return Paciente(
            nombre=doc.get("nombre", "Sin nombre"),
            apellido=doc.get("apellido", "Sin apellido"),
            id_mongo=doc.get("_id"),
            genero=doc.get("genero")
        )

    def nombre_completo(self):
        return f"{self.nombre} {self.apellido}"