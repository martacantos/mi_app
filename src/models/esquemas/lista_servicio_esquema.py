from pydantic import BaseModel, Field, field_validator, ConfigDict
from typing import Optional, Literal


class ListaServicioSchema(BaseModel):
    # Permite interactuar con los formatos de diccionarios de MongoDB
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)
    
    # El ID es opcional porque al crear una cita nueva, Mongo generará el _id después
    id: Optional[str] = Field(None, alias="_id")
    
    id_paciente: str = Field(..., min_length=1, description="ID del paciente asociado")
    fecha_hora: str = Field(..., description="Día y hora prevista (YYYY-MM-DD HH:MM)")
    
    # Restricción estricta: Solo permite los dos servicios del enunciado
    servicio: Literal["consulta", "enfermeria"] = Field(..., description="Servicio que se prestará")
    
    # Restricción estricta: Solo permite los tres estados del enunciado
    estado: Literal["pendiente", "atendido", "anulado"] = Field(..., description="Estado del servicio")

    