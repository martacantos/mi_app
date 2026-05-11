class Paciente:
    def __init__(self, nombre, apellido, edad, genero, id_mongo=None):
        self.id = str(id_mongo) if id_mongo else None
        self.nombre = str(nombre)
        self.apellido = str(apellido)
        self.edad = int(edad)
        self.genero = str(genero)

    def to_dict(self):
        """Convierte el objeto a diccionario para guardarlo en MongoDB"""
        return {
            "nombre": self.nombre,
            "apellido": self.apellido,
            "edad": self.edad,
            "genero": self.genero
        }

    @staticmethod
    def from_dict(data):
        """Crea un objeto Paciente desde un diccionario de MongoDB"""
        return Paciente(
            id_mongo=data.get("_id"),
            nombre=data.get("nombre"),
            apellido=data.get("apellido"),
            edad=data.get("edad"),
            genero=data.get("genero")
        )