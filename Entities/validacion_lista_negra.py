from typing import Optional
from pydantic import BaseModel

class ListaNegra (BaseModel):
    id: Optional[str] 
    numero: Optional[int] 
    rfc: Optional[str] 
    razon_social: Optional[str] 
    situacion: Optional[str] 
    fecha_oficio_global: Optional[str] 
    pagina_sat_presuntos: Optional[str] 
    dof: Optional[str] 
    desvirtuados: Optional[str] 
    contribuyentes_desvirtuaron: Optional[str] 
    dof_desvirtuaron: Optional[str] 
    global_definitivos: Optional[str] 
    definitivos: Optional[str] 
    dof_definitivos: Optional[str] 
    numero_sentencia: Optional[str] 
    sentencia: Optional[str] 
    sentencia_1: Optional[str] 
    dof_sentencia: Optional[str] 
    unnamed: Optional[str] 
    otro_1: Optional[str] 
    otro_2: Optional[str] 
    
class ValidacionListaNegra (BaseModel):
    rcf: Optional[str] = None

class ResponseListaNegra (BaseModel):
    existe: Optional[bool] = None
    detalle: Optional[ListaNegra]