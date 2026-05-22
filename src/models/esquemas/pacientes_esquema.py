from pydantic import BaseModel, Field, ConfigDict, model_validator
from typing import Optional, Any
from datetime import date

class PacienteSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True, from_attributes=True)
    
    id: Optional[str] = Field(None, alias="_id")
    nombre: str = Field(..., min_length=2, max_length=50)
    apellidos: str = Field(..., min_length=2, max_length=100) 
    genero: str = Field(..., pattern="^(male|female|other|unknown)$")
    fecha_nacimiento: date = Field(...)

    @property
    def nombre_completo(self) -> str:
        return f"{self.nombre} {self.apellidos}"

    @model_validator(mode='before')
    @classmethod
    def limpiar_y_preparar_claves(cls, data: Any) -> Any:
        if isinstance(data, dict):
            # Limpiamos posibles espacios en las claves del diccionario de Mongo
            data = {k.strip(): v for k, v in data.items()}
            
                
        return data

    