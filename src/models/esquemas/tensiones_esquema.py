from pydantic import BaseModel, Field, model_validator, field_validator, ConfigDict
from typing import Any, Literal
from datetime import datetime

class TensionSchema(BaseModel):
    # Usamos ConfigDict para que acepte diccionarios de Mongo y tipos extraños
    model_config = ConfigDict(from_attributes=True, populate_by_name=True)
    
    id_paciente: str = Field(..., min_length=1)
    fecha: str 

    sistolica: int = Field(..., ge=40, le=250, description="Tensión sistólica")
    diastolica: int = Field(..., ge=30, le=160, description="Tensión diastólica")

    #  Nuevos requisitos del enunciado con restricciones Pydantic fijas
    metodo: str = Field(..., min_length=1, description="Método empleado para la toma")
    sitio_cuerpo: str = Field(..., min_length=1, description="Sitio del cuerpo donde se tomó")
    tamano_brazalete: str = Field(..., min_length=1, description="Tamaño del brazalete")
    dispositivo: str = Field(..., min_length=1, description="Dispositivo empleado")
    
    # Restricción según los valores admitidos en el atributo state de FHIR Observation
    estado: Literal["registered", "preliminary", "final", "amended", "corrected", "cancelled", "entered-in-error", "unknown"] = Field(..., description="Estado FHIR Observation")
    
    descripcion: str = Field(..., min_length=1, max_length=250, description="Descripción textual breve")
    en_rango: bool = Field(..., description="Establece si sistólica < 140 y diastólica < 90")

    @model_validator(mode='before')
    @classmethod
    def extraer_valores(cls, data: Any) -> Any:
        # Si los datos vienen con el diccionario "valores", sacamos los datos a la superficie
        if isinstance(data, dict):
            if "valores" in data:
                valores = data.get("valores", {})
                data["sistolica"] = valores.get("sistolica", 0)
                data["diastolica"] = valores.get("diastolica", 0)
                # Extraemos también los nuevos datos de LOINC del subdocumento
                data["metodo"] = valores.get("metodo")
                data["sitio_cuerpo"] = valores.get("sitio_cuerpo")
                data["tamano_brazalete"] = valores.get("tamano_brazalete")
                data["dispositivo"] = valores.get("dispositivo")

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