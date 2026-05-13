from pydantic import BaseModel, Field, model_validator
from typing import Optional, Any
from datetime import datetime

class TensionSchema(BaseModel):
    id: Optional[str] = Field(None, alias="_id")
    id_paciente: str
    fecha: Any # Lo ponemos Any para que no de guerra con formatos raros por ahora
    sistolica: int = 0
    diastolica: int = 0

    @model_validator(mode='before')
    @classmethod
    def extraer_valores(cls, data: Any) -> Any:
        # Si los datos vienen con el diccionario "valores", sacamos los datos a la superficie
        if isinstance(data, dict) and "valores" in data:
            valores = data.get("valores", {})
            data["sistolica"] = valores.get("sistolica", 0)
            data["diastolica"] = valores.get("diastolica", 0)
        return data

    class Config:
        populate_by_name = True