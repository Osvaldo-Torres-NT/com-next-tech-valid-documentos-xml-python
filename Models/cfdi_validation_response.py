from typing import List, Optional
from datetime import datetime
from pydantic import BaseModel

class ValidationDetail (BaseModel):
    ValidationName: str = "Validación de Estructura CFDI 4.0"
    Passed: Optional[bool] = None
    Message: Optional[str] = None
    ErrorCode: Optional[str] = None

class CfdiValidationResponse(BaseModel):
    IsValid: Optional[bool] = None
    Message: Optional[str] = None
    ValidationDetails: List[ValidationDetail] = []
    ProcessedAt: datetime

class EValidaciones(BaseModel):
    RFC_Receptor: Optional[str] = None
    
class ResponseValidacionLocal(BaseModel):
    validacion: Optional[str] = None
    tipo_validacion: Optional[bool] = None
    resultado: Optional[bool] = None
    mensaje: Optional[str] = None