from models.esquemas.lista_servicio_esquema import ListaServicioSchema
from bson import ObjectId

class ListaRepository:
    def __init__(self, db):
        self.coleccion = db["lista_servicios"]

    def obtener_por_servicio_y_estado(self, servicio: str, estado: str):
        # Filtra las citas pendientes de la cola (Ej: servicio="consulta" y estado="pendiente")
        documentos = self.coleccion.find({"servicio": servicio, "estado": estado})
        return [ListaServicioSchema.model_validate(doc) for doc in documentos]

    def alta_cita(self, datos_cita: dict):
        # Inserta una nueva cita en la cola de espera (RF Gestión de consultas / RF Consulta médica)
        self.coleccion.insert_one(datos_cita)
        # 🚨 AÑADE ESTA LÍNEA DEBAJO PARA ESPIAR:
        print(f"Cita guardada con exito")

    def modificar_estado_cita(self, id_documento, nuevo_estado: str):
        # Cambia el estado a "atendido" o "anulado" usando el _id real de Mongo
        self.coleccion.update_one(
            {"_id": ObjectId(id_documento) if isinstance(id_documento, str) else id_documento},
            {"$set": {"estado": nuevo_estado}}
        )

    def obtener_cola_enfermeria(self):
    # Buscamos en la colección 'lista' los servicios de enfermería pendientes
    # Usamos llaves {} para traer todos los pendientes sin importar la hora exacta, cumpliendo KISS
        query = {
            "servicio": "enfermería",
            "estado": "pendiente"
        }
        return list(self.db.lista.find(query))