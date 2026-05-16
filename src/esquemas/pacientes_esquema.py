from pydantic import BaseModel, Field, ConfigDict, model_validator
from typing import Optional, Any

class PacienteSchema(BaseModel):
    model_config = ConfigDict(populate_by_name=True, from_attributes=True)
    
    id: Optional[str] = Field(None, alias="_id")
    nombre: str = Field(..., min_length=2, max_length=50)
    apellido: str = Field(..., min_length=2, max_length=50)
    genero: str = Field(..., alias="género", pattern="^(masculino|femenino|otro)$")

    @property
    def nombre_completo(self) -> str:
        return f"{self.nombre} {self.apellido}"

    @model_validator(mode='before')
    @classmethod
    def limpiar_y_preparar_claves(cls, data: Any) -> Any:
        if isinstance(data, dict):
            # 1. Limpiamos posibles espacios en las claves del diccionario de Mongo
            # Esto soluciona si en la DB pone "genero " con un espacio al final
            data = {k.strip(): v for k, v in data.items()}
            
        return data

    