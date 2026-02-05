from typing import Optional
from pydantic import BaseModel

class Response(BaseModel):
    code: Optional[int]
    estatus: Optional[str]
    mensaje: Optional[str]
    cfdi_id: Optional[int] = None
