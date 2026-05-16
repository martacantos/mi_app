from pydantic import BaseModel, Field, model_validator, field_validator, ConfigDict
from typing import Any
from datetime import datetime

class TensionSchema(BaseModel):
    # Usamos ConfigDict para que acepte diccionarios de Mongo y tipos extraños
    model_config = ConfigDict(from_attributes= True, populate_by_name= True)
    
    id_paciente: str = Field(..., min_length=1)
    fecha: str 

    sistolica: int = Field(..., ge=40, le=250, description="Tensión sistólica")
    diastolica: int = Field(..., ge=30, le=160, description="Tensión diastólica")

    @model_validator(mode='before')
    @classmethod
    def extraer_valores(cls, data: Any) -> Any:
        # Si los datos vienen con el diccionario "valores", sacamos los datos a la superficie
        if isinstance(data, dict) and "valores" in data:
            # 1. Extraer valores del diccionario anidado
            if "valores" in data:
                valores = data.get("valores", {})
                data["sistolica"] = valores.get("sistolica", 0)
                data["diastolica"] = valores.get("diastolica", 0)

            fecha_valor = data.get("fecha")
            if isinstance(fecha_valor, datetime):
                data["fecha"] = fecha_valor.strftime("%Y-%m-%d %H:%M")
        return data
    
    @field_validator('diastolica')
    @classmethod
    def validar_proporcion(cls, v: int, info):
        if 'sistolica' in info.data and v >= info.data['sistolica']:
            raise ValueError('La diastólica no puede ser mayor o igual que la sistólica')
        return v
