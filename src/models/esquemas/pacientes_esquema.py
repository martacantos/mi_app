from pydantic import BaseModel, Field
from typing import Optional

class PacienteSchema(BaseModel):
    # El alias permite que Pydantic lea "_id" de Mongo y lo guarde como "id"
    id: Optional[str] = Field(None, alias="_id")
    nombre: str
    apellido: str
    genero: str = "No especificado"

    class Config:
        # Esto es necesario para que reconozca los alias (_id) al cargar datos
        populate_by_name = True