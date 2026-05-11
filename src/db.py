from pymongo import MongoClient

def conectar_db():
    # Usamos localhost y el nombre de tu base de datos de Compass
    client = MongoClient("mongodb://localhost:27017/")
    return client["aplicacion"]
