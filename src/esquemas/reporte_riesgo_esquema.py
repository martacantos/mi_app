from pydantic import BaseModel, Field, ConfigDict

class ReporteRiesgoSchema(BaseModel):
    # Usamos la configuración estándar de V2
    model_config = ConfigDict(from_attributes=True)

    # Datos que necesita la vista de alertas para mostrar la información clara
    id_paciente: str
    nombre_completo: str
    sistolica_max: int = Field(..., description="La tensión más alta registrada")
    diastolica_max: int = Field(..., description="La tensión diastólica más alta registrada")
    nivel_riesgo: str = Field(..., pattern="^(Riesgo Moderado|Riesgo Alto|Crisis Hipertensiva)$")
    mensaje_alerta: str